"""Mixed per-site allocation: resolve a {site: family} map into a full config."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Optional, Union

from .spec import SiteSpec, QuantSpec, load_family

# site type -> (module_kwargs key, input_qact key). LN is spelled "norm" in the
# integer module kwargs but "ln" in the input-QAct map: bridge that here.
_SITE_TYPES = ("ln", "gelu", "softmax")
_MKW_KEY = {"ln": "norm", "gelu": "gelu", "softmax": "softmax"}
_INPUT_KEY = {"ln": "ln", "gelu": "gelu", "softmax": "softmax"}

FP16 = "fp16"  # sentinel: leave this site in floating point


@dataclass(frozen=True)
class ResolvedSite:
    """One site's fully-resolved integer config, pulled from its family's yaml."""

    family: str  # poly | bit | hpoly | log
    site_type: str  # ln | gelu | softmax
    module_kwargs: dict  # the integer approximation's constructor kwargs
    input_qact: SiteSpec  # how the activation *entering* this site is quantized
    # cross-site edges (declared + validated, never silently shared):
    gelu_scale_source: Optional[str] = None  # gelu only: "activation" | "fc1_weight"
    needs_out_qact: bool = False  # ln only: FQ-ViT PTF folds output-quant into LN


@dataclass(frozen=True)
class MixedSpec:
    """A whole-tower allocation: every site's ResolvedSite + the linear config."""

    sites: Dict[str, ResolvedSite]  # site_key -> ResolvedSite (fp16 sites omitted)
    linear_act: Optional[SiteSpec]  # None => linears stay FP16
    linear_weight: Optional[SiteSpec]

    def describe(self) -> str:
        """One-line-per-site dump for the run log (rule 7: log the config)."""
        lines = ["MixedSpec:"]
        for key, r in self.sites.items():
            extra = ""
            if r.site_type == "gelu":
                extra = f" scale_src={r.gelu_scale_source}"
            if r.needs_out_qact:
                extra += " +out_qact"
            # observer/calibration_mode look like detail but are not: switching the
            # LayerNorm input observer is worth several points of accuracy.
            lines.append(
                f"  {key}: family={r.family} in={r.input_qact.bit}/{r.input_qact.observer}"
                f"/{r.input_qact.calibration_mode} "
                f"out={r.module_kwargs.get('bit_type', '-')}{extra}"
            )
        if self.linear_act is None:
            lines.append("  linear: fp16")
        else:
            lines.append(
                f"  linear: W8A8 (act={self.linear_act.bit}/{self.linear_act.observer}"
                f"/{self.linear_act.calibration_mode}, "
                f"w={self.linear_weight.bit}/{self.linear_weight.observer}"
                f"/{self.linear_weight.calibration_mode})")
        return "\n".join(lines)

    def as_record(self) -> dict:
        """Machine-readable form of the same thing, for the run sidecar.

        `describe()` goes to the run log, which is easy to lose. This mirrors it into
        the sidecar, which is always written.
        """
        def _spec(s):
            return None if s is None else {
                "bit": s.bit, "observer": s.observer,
                "calibration_mode": s.calibration_mode}
        return {
            "sites": {k: {"family": r.family,
                          "input_qact": _spec(r.input_qact),
                          "out_bit": r.module_kwargs.get("bit_type", None),
                          **({"gelu_scale_source": r.gelu_scale_source}
                             if r.site_type == "gelu" else {})}
                      for k, r in self.sites.items()},
            "linear_act": _spec(self.linear_act),
            "linear_weight": _spec(self.linear_weight),
        }


def _site_type_of(site_key: str) -> str:
    t = site_key.rsplit(".", 1)[-1]
    if t not in _SITE_TYPES:
        raise ValueError(
            f"site key {site_key!r} must end in one of {_SITE_TYPES} (got {t!r})"
        )
    return t


def _resolve_one(site_key: str, choice: Union[str, dict]) -> Optional[ResolvedSite]:
    """Resolve one site's allocation entry; returns None for an fp16 site."""
    site_type = _site_type_of(site_key)

    if isinstance(choice, dict):
        family = choice.get("family")
        out_bit = choice.get("out_bit")
        if family is None:
            raise ValueError(f"{site_key}: dict entry must have a 'family' key")
    else:
        family, out_bit = choice, None

    if family == FP16:
        if out_bit is not None:
            raise ValueError(f"{site_key}: 'out_bit' is meaningless for an fp16 site")
        return None

    spec = load_family(family)
    mkw_key = _MKW_KEY[site_type]

    # (validation #3) reject a family that has no integer approximation for this
    # site: e.g. `gelu: log`, which would SILENTLY fall back to FP nn.GELU and
    # masquerade as "integer". Force the caller to write fp16 if that's intended.
    mkw = spec.module_kwargs.get(mkw_key)
    if not mkw:
        raise ValueError(
            f"{site_key}: family '{family}' provides no integer {site_type} "
            f"(it would silently run FP). Write '{FP16}' if that is intended."
        )

    module_kwargs = dict(mkw)
    if out_bit is not None:
        if site_type != "softmax":
            raise ValueError(f"{site_key}: 'out_bit' override is softmax-only")
        module_kwargs["bit_type"] = out_bit

    return ResolvedSite(
        family=family,
        site_type=site_type,
        module_kwargs=module_kwargs,
        input_qact=spec.input_qact[_INPUT_KEY[site_type]],
        gelu_scale_source=spec.gelu_scale_source if site_type == "gelu" else None,
        needs_out_qact=(site_type == "ln" and family == "log"),
    )


def _resolve_linear(choice: str) -> tuple:
    """Return (linear_act, linear_weight) SiteSpecs, or (None, None) for fp16.

    Linear settings are identical across the family yamls (int8 W8A8); pull them
    from any family and assert they agree so a future divergence is caught.
    """
    if choice in (FP16, None):
        return None, None
    if choice not in ("w8a8", "w4a8"):
        raise ValueError(f"linear: expected 'w8a8', 'w4a8' or '{FP16}', got {choice!r}")
    acts, weights = set(), set()
    ref_a = ref_w = None
    for fam in ("poly", "bit", "hpoly", "log"):
        s = load_family(fam)
        a, w = s.input_qact["linear_act"], s.input_qact["linear_weight"]
        acts.add((a.bit, a.observer, a.calibration_mode))
        weights.add((w.bit, w.observer, w.calibration_mode))
        ref_a, ref_w = a, w
    if len(acts) != 1 or len(weights) != 1:
        raise ValueError(
            "linear W8A8 settings diverge across family yamls; promote them to a "
            f"shared base (act variants={acts}, weight variants={weights})"
        )
    if choice == "w4a8":
        # The encoder's linear weights drop to 4 bits while its activations stay at 8,
        # so "W4A8" describes the encoder as well as the decoder. Only the weight bit
        # changes; observer and calibration mode are unchanged.
        from dataclasses import replace as _replace
        ref_w = _replace(ref_w, bit="int4")
    return ref_a, ref_w


def resolve_mixed(allocation: Dict[str, Union[str, dict]]) -> MixedSpec:
    """Compose a MixedSpec from a {site_key: family|dict} allocation.

    A ``"linear"`` key (value ``"w8a8"`` or ``"fp16"``) configures the encoder
    linears; omit it to leave linears FP16.

    Validation (fail loud, never silently mis-run):
      - a family that lacks an integer approximation for a site is rejected;
      - ``out_bit`` overrides are softmax-only;
      - ``gelu_scale_source == 'fc1_weight'`` requires the linears to be active
        (it reads ``fc1.quantizer.scale``).
    """
    linear_choice = allocation.get("linear")
    linear_act, linear_weight = _resolve_linear(linear_choice)

    sites: Dict[str, ResolvedSite] = {}
    for key, choice in allocation.items():
        if key == "linear":
            continue
        resolved = _resolve_one(key, choice)
        if resolved is not None:
            sites[key] = resolved

    # (validation #1) fc1_weight GELU scale needs the linear path (fc1.quantizer).
    for key, r in sites.items():
        if r.gelu_scale_source == "fc1_weight" and linear_act is None:
            raise ValueError(
                f"{key}: gelu_scale_source='fc1_weight' reads fc1.quantizer.scale, "
                f"but linears are FP16. Set linear: w8a8 or use gelu_scale_source "
                f"'activation' (family {r.family}.yaml)."
            )

    return MixedSpec(sites=sites, linear_act=linear_act, linear_weight=linear_weight)


def single_family_allocation(family: str, sites) -> Dict[str, str]:
    """Backward-compat: build a degenerate allocation equal to the old
    ``--family X --sites ...`` behaviour, so one code path serves both.

    ``sites`` is the CLI subset (e.g. ``["ln", "gelu", "softmax", "linear"]``).
    """
    alloc: Dict[str, str] = {}
    for s in sites:
        if s == "linear":
            alloc["linear"] = "w8a8"
        elif s in _SITE_TYPES:
            alloc[s] = family
        else:
            raise ValueError(f"unknown site {s!r} (expected {_SITE_TYPES} or 'linear')")
    return alloc


def mixed_from_quantspec(spec: QuantSpec, sites) -> MixedSpec:
    """Wrap an already-resolved single-family :class:`QuantSpec` as a degenerate
    MixedSpec: the backward-compat bridge for ``--family`` plus the sweep
    overrides (``--observer``/``--ln-bit``/...), which mutate the QuantSpec.

    Unlike :func:`resolve_mixed` (which re-reads the yamls and is strict), this
    takes the *given* spec verbatim, so every override is preserved and the
    new mixed code path reproduces the old single-family numbers exactly. It also
    mirrors the old tower's leniency: a family with no integer approximation for a
    site (e.g. ``log`` GELU) is silently skipped → that site stays FP, matching
    ``if gelu_kwargs`` in the pre-mixed ``quantize_siglip_tower``.
    """
    site_set = set(sites)
    resolved: Dict[str, ResolvedSite] = {}
    for stype in _SITE_TYPES:
        if stype not in site_set:
            continue
        mkw = spec.module_kwargs.get(_MKW_KEY[stype])
        if not mkw:  # family provides no integer approx here -> leave FP (old behaviour)
            continue
        resolved[stype] = ResolvedSite(
            family=spec.family,
            site_type=stype,
            module_kwargs=dict(mkw),
            input_qact=spec.input_qact[_INPUT_KEY[stype]],
            gelu_scale_source=spec.gelu_scale_source if stype == "gelu" else None,
            needs_out_qact=(stype == "ln" and spec.family == "log"),
        )
    lin = "linear" in site_set
    return MixedSpec(
        sites=resolved,
        linear_act=spec.input_qact.get("linear_act") if lin else None,
        linear_weight=spec.input_qact.get("linear_weight") if lin else None,
    )
