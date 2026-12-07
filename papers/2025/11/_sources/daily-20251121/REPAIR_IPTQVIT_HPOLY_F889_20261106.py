import torch
import torch.nn as nn
import torch.nn.functional as F
import math
import numpy as np
from scipy.optimize import curve_fit
from scipy.special import erf
import math
from ..observer import build_observer
from ..quantizer import build_quantizer
from ..bit_type import BIT_TYPE_DICT

from ..qact import QAct

class QIntLayerNorm(nn.LayerNorm):
    """
    Class to quantize given LayerNorm layer

    Parameters:
    ----------
    output_bit : int
        Bitwidth for the LayerNorm output.
    overflow_handling : bool, default True
        Whether to do overflow handling if the intermediate values are larger than 32-bit.
    quant_mode : 'none' or 'symmetric', default 'none'
        The mode for quantization. 'none' for no quantization.
    force_dequant : str, default 'none'
        Force dequantize LayerNorm if either 'layernorm' or 'nonlinear' is given.
    """
    def __init__(self,
                 normalized_shape,
                 eps=1e-6,
                 elementwise_affine=True,
                 overflow_handling=True,
                 **kwargs):
        super(QIntLayerNorm, self).__init__(normalized_shape,
                                            eps,
                                            elementwise_affine)
        self.overflow_handling = overflow_handling
        self.register_buffer('shift', torch.zeros(1))
        self.dim_sqrt = None
        self.mode = 'ln'
        self.loop = kwargs['n']
        self.quant = False


    def set_shift(self, y_int):
        with torch.no_grad():
            y_sq_int = y_int ** 2
            var_int = torch.sum(y_sq_int, axis=2, keepdim=True)
            shift = (torch.log2(torch.sqrt(var_int / 2**32)).ceil()).max()
            self.shift = torch.max(self.shift, shift)

    def overflow_fallback(self, y_int):
        self.set_shift(y_int)
        y_int_shifted = torch.floor(y_int / 2 ** self.shift)
        y_sq_int = y_int_shifted ** 2
        var_int = torch.sum(y_sq_int, axis=2, keepdim=True)
        return var_int

    def forward(self, x, in_quantizer = None,
                out_quantizer = None,
                in_scale_expand = 1):
        if self.mode == 'ln':
            x = F.layer_norm(x, self.normalized_shape, self.weight, self.bias,
                             self.eps)
        elif self.mode == 'int':

            if self.dim_sqrt is None:
                n = torch.tensor(x.shape[2], dtype=torch.float) # feature dim(768)
                self.dim_sqrt = torch.sqrt(n).to(x.device)

            # Normalization: computes mean and variance(std)
            scaling_factor = in_quantizer.scale
            if in_scale_expand != 1 and scaling_factor.dim() != 0 and -1 not in scaling_factor.shape:
                scaling_factor = scaling_factor.unsqueeze(-1).expand(
                    -1, in_scale_expand).T.reshape(-1)
            x_int = x / scaling_factor
            mean_int = torch.round(x_int.mean(axis=2, keepdim=True))
            y_int = x_int - mean_int
            y_int_shifted = torch.floor(y_int / 2 ** self.shift) # avoid overflow
            y_sq_int = y_int_shifted ** 2
            var_int = torch.sum(y_sq_int, axis=2, keepdim=True)

            # overflow handling in training stage
            if self.overflow_handling:
                if var_int.max() >= 2**32:
                    var_int = self.overflow_fallback(y_int)
                    # assert var_int.max() < 2**32

            # To be replaced with integer-sqrt kernel that produces the same output
            std_int = torch.floor(torch.sqrt(var_int)) * 2 ** self.shift


            factor = torch.floor((2**32 - 1) / std_int)
            y_int = torch.floor(y_int * factor / 2)
            scaling_factor = self.dim_sqrt / 2**31

            # scaling and shifting
            bias = self.bias.data.detach() / (self.weight.data.detach())
            bias_int = torch.floor(bias / scaling_factor)

            y_int = y_int + bias_int
            scaling_factor = scaling_factor * self.weight
            x = y_int * scaling_factor
        else:
            raise NotImplementedError("Undefined mode !")
        return x


    def module_open_calibrate(self):
        self.calibrate = True


    def module_open_last_calibrate(self):
        self.last_calibrate = True


    def module_close_calibrate(self):
        self.calibrate = False


    def module_close_last_calibrate(self):
        self.last_calibrate = False


    def module_quant(self):
        self.mode = 'int'
        self.quant = True


    def module_dequant(self):
        self.mode = 'ln'
        self.quant = False


class QIntGELU(nn.Module):
    """
    Class to quantize given GELU layer

    Parameters:
    ----------
    quant_mode : 'none' or 'symmetric', default 'none'
        The mode for quantization. 'none' for no quantization.
    force_dequant : str, default 'none'
        Force dequantize GELU if either 'gelu' or 'nonlinear' is given.
    """
    def __init__(self,
                 is_int=False,
                 quant=False,
                 calibrate=False,
                 last_calibrate=False,
                 bit_type=BIT_TYPE_DICT['uint8'],
                 calibration_mode='layer_wise',
                 observer_str='minmax',
                 quantizer_str='uniform',
                 **kwargs):
        super(QIntGELU, self).__init__()

        self.is_int = is_int
        self.quant = quant
        self.calibrate = calibrate
        self.last_calibrate = last_calibrate
        self.bit_type = bit_type
        self.calibration_mode = calibration_mode
        self.observer_str = observer_str
        self.quantizer_str = quantizer_str
        self.type = 'poly'
        self.bias = 0

        self.module_type = 'activation'
        self.observer = build_observer(self.observer_str, self.module_type,
                                       self.bit_type, self.calibration_mode)
        self.quantizer = build_quantizer(self.quantizer_str, self.bit_type,
                                         self.observer, self.module_type)

        self.k = 1.4142
        self.n = kwargs['n'] # sufficiently large integer

        self.coeff = [-0.019913, -2.698088, 1]
        self.coeff[2] /= self.coeff[0]
        self.degree = 4

        self.data_aware_coeff_calibration = False
        self.data_aware_coeff_score = None


    def int_erf(self, x_int, scaling_factor):
        with torch.no_grad():
            b_int = torch.floor(self.coeff[1] / scaling_factor)
            c_int = torch.floor(self.coeff[2] / scaling_factor ** self.degree)
        with torch.no_grad():
            sign = torch.sign(x_int)
        abs_int = torch.abs(x_int)
        abs_int = torch.min(abs_int, -b_int)

        y_int = (abs_int + b_int) ** self.degree + c_int
        y_int = sign * y_int
        scaling_factor = scaling_factor ** self.degree * self.coeff[0]
        y_int = torch.floor(y_int / 2 ** self.n)
        scaling_factor = scaling_factor * 2 ** self.n

        return y_int, scaling_factor


    def coefficient_calibration(self, x, scaling_factor=None,):

        def L_erf(x, a, b):
            x_clipped = np.minimum(np.abs(x), -b)
            return np.sign(x) * (a * (x_clipped + b)**4 + 1)

        def erf_function(x):
            return erf(x)

        int_x = (x / scaling_factor).clone()
        int_x = torch.mean(int_x, dim=0)
        int_x_cpu = torch.abs(int_x).to('cpu').flatten().numpy()
        int_x_max = max(abs(int_x_cpu.max()), abs(int_x_cpu.min()))
        b = -int_x_max
        x_data = np.linspace(0, -b, 6000)
        y_data = erf_function(x_data)
        initial_guess = [-0.019913, -int_x_max]  # Initial guesses for a and b
        params, pcov = curve_fit(lambda x, a, b: L_erf(x, a, b), x_data, y_data, p0=initial_guess,)
        coeff_a, coeff_b = params
        score = 1 / np.sum(np.diag(pcov))

        return coeff_a, coeff_b, score


    def forward(self, x, scaling_factor=None):
        if self.is_int and scaling_factor is not None:
            if self.data_aware_coeff_calibration:
                a, b, score = self.coefficient_calibration(x, scaling_factor)
                if self.data_aware_coeff_score == None:
                    self.coeff[0] = a
                    self.coeff[1] = b
                    self.data_aware_coeff_score = score
                else:
                    if score > self.data_aware_coeff_score:
                        self.coeff[0] = a
                        self.coeff[1] = b
                        self.data_aware_coeff_score = score
            x_int = x / scaling_factor + self.bias
            sigmoid_int, sigmoid_scaling_factor = self.int_erf(x_int, scaling_factor / self.k)
            shift_int = torch.floor(1. / sigmoid_scaling_factor)

            x_int = x_int * (sigmoid_int + shift_int)
            scaling_factor = scaling_factor * sigmoid_scaling_factor / 2
            return x_int * scaling_factor
        else:
            x = F.gelu(x)
            if self.calibrate:
                self.quantizer.observer.update(x)
                if self.last_calibrate:
                    self.quantizer.update_quantization_params(x)
            if not self.quant:
                return x
            x = self.quantizer(x)
            return x

    def module_clear_data_aware_coefficient_calibrate(self):
        self.coeff = [-0.019913, -2.698088, 1]
        self.coeff[2] /= self.coeff[0]


    def module_open_calibrate(self):
        self.calibrate = True


    def module_open_last_calibrate(self):
        self.last_calibrate = True


    def module_close_calibrate(self):
        self.calibrate = False


    def module_close_last_calibrate(self):
        self.last_calibrate = False


    def module_quant(self):
        self.quant = True
        self.is_int = True


    def module_dequant(self):
        self.quant = False
        self.is_int = False


    def module_open_data_aware_coefficient_calibrate(self):
        self.data_aware_coeff_calibration = True


    def module_close_data_aware_coefficient_calibrate(self):
        self.data_aware_coeff_calibration = False


class QIntSoftmax(nn.Module):
    """
    Implementation of Shiftmax
    Class to quantize given Softmax layer
    """

    def __init__(self,
                 is_int=False,
                 quant=False,
                 calibrate=False,
                 last_calibrate=False,
                 bit_type=BIT_TYPE_DICT['uint8'],
                 calibration_mode='layer_wise',
                 observer_str='minmax',
                 quantizer_str='uniform',
                 **kwargs):
        super(QIntSoftmax, self).__init__()

        self.is_int = is_int
        self.quant = quant
        self.calibrate = calibrate
        self.last_calibrate = last_calibrate
        self.bit_type = bit_type
        self.calibration_mode = calibration_mode
        self.observer_str = observer_str
        self.quantizer_str = quantizer_str

        self.module_type = 'activation'
        self.observer = build_observer(self.observer_str, self.module_type,
                                       self.bit_type, self.calibration_mode)
        self.quantizer = build_quantizer(self.quantizer_str, self.bit_type,
                                         self.observer, self.module_type)
        self.n = kwargs['n']  # sufficiently large integer
        #The minimum value for ensuring accuracy (varies depending on models)

    # The fractional term approximates ln2 as (0.1011 0001)_2 = 0.69140625: four
    # right shifts and three adds. Widening r by 2 ** PHI_P first costs nothing (r is
    # an integer and PHI_P is the widest shift) and leaves every floor exact, so the
    # constant's own 0.23% is the whole approximation error.
    PHI_P = 8
    PHI_SHIFTS = (1, 3, 4, 8)

    def _phi(self, r):
        """ln2 * r by shifts and adds alone."""
        R = r * 2 ** self.PHI_P
        acc = sum(torch.floor(R / 2 ** k) for k in self.PHI_SHIFTS)
        return acc / 2 ** self.PHI_P

    def int_exp_shift(self, x_int, scaling_factor):
        x_int = x_int + torch.floor(x_int / 2) - torch.floor(x_int / 2 ** 4)

        with torch.no_grad():
            x0_int = torch.floor(-1.0 / scaling_factor)
        x_int = torch.max(x_int, self.n * x0_int)

        q = torch.floor(x_int / x0_int)
        r = x_int - x0_int * q
        exp_int = self._phi(r) - x0_int
        exp_int = torch.clamp(torch.floor(exp_int * 2 ** (self.n - q)), min=0)
        scaling_factor = scaling_factor / 2 ** self.n
        return exp_int, scaling_factor


    def forward(self, x, scaling_factor):
        if self.is_int and scaling_factor is not None:
            x_int = x / scaling_factor
            x_int_max, _ = x_int.max(dim=-1, keepdim=True)
            x_int = x_int - x_int_max

            exp_int, exp_scaling_factor = self.int_exp_shift(x_int, scaling_factor)
            exp_int_sum = exp_int.sum(dim=-1, keepdim=True)

            exp_int_sum.clamp_max_(2**32-1)
            factor = torch.floor((2**32-1) / exp_int_sum)
            exp_int = torch.floor(exp_int * factor / 2 ** (31-self.bit_type.bits+1))
            scaling_factor = torch.tensor(
                [1 / 2 ** (self.bit_type.bits)], device=exp_int.device)

            return exp_int * scaling_factor
        else:
            x = x.softmax(dim=-1)
            if self.calibrate:
                self.quantizer.observer.update(x)
                if self.last_calibrate:
                    self.quantizer.update_quantization_params(x)
            if not self.quant:
                return x
            x = self.quantizer(x)
            return x


    def module_open_calibrate(self):
        self.calibrate = True


    def module_open_last_calibrate(self):
        self.last_calibrate = True


    def module_close_calibrate(self):
        self.calibrate = False


    def module_close_last_calibrate(self):
        self.last_calibrate = False


    def module_quant(self):
        self.quant = True
        self.is_int = True


    def module_dequant(self):
        self.quant = False
        self.is_int = False
