import{a as e,c as t,d as n,f as r,n as i,o as a,p as o,r as s,s as c,t as l,u,v as d}from"./src-P2v62Th3.js";var f=r(),p=d(o(),1),m=u();function h(e){let n={a:`a`,annotation:`annotation`,blockquote:`blockquote`,code:`code`,em:`em`,h2:`h2`,h3:`h3`,img:`img`,li:`li`,math:`math`,mi:`mi`,mn:`mn`,mrow:`mrow`,msup:`msup`,p:`p`,pre:`pre`,semantics:`semantics`,span:`span`,strong:`strong`,sup:`sup`,ul:`ul`,...e.components};return(0,m.jsxs)(m.Fragment,{children:[(0,m.jsx)(n.p,{children:`Today, we introduce two new GLM family members: GLM-4.5 and GLM-4.5-Air — our latest flagship models. GLM-4.5 is built with 355 billion total parameters and 32 billion active parameters, and GLM-4.5-Air with 106 billion total parameters and 12 billion active parameters. Both  are designed to unify reasoning, coding, and agentic capabilities into a single model in order to satisfy more and more complicated requirements of fast rising agentic applications.`}),`
`,(0,m.jsxs)(n.p,{children:[`Both GLM-4.5 and GLM-4.5-Air are hybrid reasoning models, offering: `,(0,m.jsx)(n.em,{children:`thinking`}),` mode for complex reasoning and tool using, and `,(0,m.jsx)(n.em,{children:`non-thinking`}),` mode for instant responses. They are available on `,(0,m.jsx)(n.a,{href:`https://chat.z.ai`,children:`Z.ai`}),`, `,(0,m.jsx)(n.a,{href:`https://docs.z.ai/guides/llm/glm-4.5`,children:`Z.ai API`}),` and open-weights are avaiable at `,(0,m.jsx)(n.a,{href:`https://huggingface.co/collections/zai-org/glm-45-687c621d34bda8c9e4bf503b`,children:`HuggingFace`}),` and `,(0,m.jsx)(n.a,{href:`https://modelscope.cn/collections/GLM-45-b8693e2a08984f`,children:`ModelScope`}),`.`]}),`
`,(0,m.jsxs)(n.p,{children:[(0,m.jsx)(n.strong,{children:`Background:`}),` LLM always targets at achieving human-level cognitive capabilities across a wide range of domains, rather than designed for specific tasks. As a good LLM model, it is necessary to deal with general problem solving, generalization, commen sense reasoning, and self-improvement. In the past five years, OpenAI's GPT-3 learns commen-sense knowledge, and o1 uses reinforcement learning to think before respond, significantly improving reasoning skills in coding, data analysis, and complex math. However, the resultant models are still not really general: some of them are good at coding, some good at math, and some good at reasoning, but none of them could achieve the best performance across all the different tasks. GLM-4.5 makes efforts toward the goal of unifying all the different capabilities.`]}),`
`,(0,m.jsx)(n.h2,{children:`Overall Performance`}),`
`,(0,m.jsx)(n.p,{children:`We compare GLM-4.5 with various models from OpenAI, Anthropic, Google DeepMind, xAI, Alibaba, Moonshot, and DeepSeek on 12 benchmarks covering agentic (3), reasoning (7), and Coding (2). Overall, GLM-4.5 is ranked at the 3rd place and GLM-4.5 Air is ranked at the 6th.`}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.img,{src:`https://z-cdn.chatglm.cn/z-blog/20250729-141203.png`,alt:``})}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.strong,{children:`Agentic Tasks`})}),`
`,(0,m.jsxs)(n.p,{children:[`GLM-4.5 is a foundation model optimized for agentic tasks. It provides 128k context length and native function calling capacity. We measure its agent ability on `,(0,m.jsxs)(n.span,{className:`katex`,children:[(0,m.jsx)(n.span,{className:`katex-mathml`,children:(0,m.jsx)(n.math,{xmlns:`http://www.w3.org/1998/Math/MathML`,children:(0,m.jsxs)(n.semantics,{children:[(0,m.jsx)(n.mrow,{children:(0,m.jsx)(n.mi,{children:`τ`})}),(0,m.jsx)(n.annotation,{encoding:`application/x-tex`,children:`\\tau`})]})})}),(0,m.jsx)(n.span,{className:`katex-html`,"aria-hidden":`true`,children:(0,m.jsxs)(n.span,{className:`base`,children:[(0,m.jsx)(n.span,{className:`strut`,style:{height:`0.4306em`}}),(0,m.jsx)(n.span,{className:`mord mathnormal`,style:{marginRight:`0.1132em`},children:`τ`})]})})]}),`-bench and BFCL-v3 (Berkeley Function Calling Leaderboard v3). On both benchmarks, GLM-4.5 matches the performance of Claude 4 Sonnet.`]}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.img,{src:`https://z-cdn.chatglm.cn/z-blog/HJ4VZkBDxe.jpg`,alt:``})}),`
`,(0,m.jsxs)(n.p,{children:[`Web browsing is a popular agentic application that requires complex reasoning and multi-turn tool using. We evaluate GLM-4.5 on the `,(0,m.jsx)(n.a,{href:`https://openai.com/index/browsecomp`,children:`BrowseComp`}),` benchmark, a challenging benchmark for web browsing that consists of complicated questions that expect short answers. With access to the web browsing tool, GLM-4.5 gives correct answers for 26.4% of all questions, clearly outperforming Claude-4-Opus (18.8%) and close to o4-mini-high (28.3%). Below the figure shows the test-time scaling accuracy of GLM-4.5 on the BrowseComp.`]}),`
`,(0,m.jsx)(`div`,{class:`flex flex-col items-center w-full`,children:(0,m.jsx)(`img`,{src:`https://z-cdn.chatglm.cn/z-blog/HyiDl_Ewge.jpg`,class:`w-1/2`})}),`
`,(0,m.jsx)(n.p,{children:`All the detailed results of different comparison models on the three Benchmarks used for eveluating model agent ability are listed in the following table.`}),`
`,(0,m.jsx)(c,{models:[`GLM-4.5`,`GLM-4.5-Air`,`o3`,`o4-mini-high`,`GPT-4.1`,`Claude 4 Opus`,`Claude 4 Sonnet`,`Gemini 2.5 Pro`,`Qwen3 235B Thinking 2507`,`DeepSeek R1 0528`,`DeepSeek V3 0324`,`Kimi K2`,`Grok4`],highlightIndex:[0,1],groups:[{benchmarks:[{name:`TAU-bench-Retail`,scores:[79.7,77.9,70.4,65.6,75.1,81.4,80.5,77,71.9,63.9,74.7,73.9,76.5]},{name:`TAU-bench-Airline`,scores:[60.4,60.8,52,49.2,48.8,59.6,60,48,58,53.5,40.4,51.2,58.4]},{name:`BFCL v3 (Full)`,scores:[77.8,76.4,72.4,67.2,68.9,74.4,75.2,61.2,71.9,63.8,64.7,71.1,66.2]},{name:`BrowseComp`,scores:[26.4,21.3,49.7,28.3,4.1,18.8,14.7,7.6,4.6,3.2,1.5,7.9,32.6]}]}]}),`
`,(0,m.jsxs)(n.blockquote,{children:[`
`,(0,m.jsx)(n.p,{children:`For TAU-bench, we use an optimized user simulator for both Retail and Airline domains. The user prompt we use can be found in Appendix.`}),`
`]}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.strong,{children:`Reasoning`})}),`
`,(0,m.jsx)(n.p,{children:`Under the thinking mode, GLM-4.5 and GLM-4.5-Air can solve complex reasoning problems including mathematics, science, and logical problems.`}),`
`,(0,m.jsx)(c,{models:[`GLM-4.5`,`GLM-4.5-Air`,`o3`,`Claude 4 Opus`,`Gemini 2.5 Pro`,`DeepSeek-R1-0528`,`Qwen3-235B-Thinking 2507`,`Grok 4`],highlightIndex:[0,1],groups:[{benchmarks:[{name:`MMLU Pro`,scores:[84.6,81.4,85.3,87.3,86.2,84.9,84.5,86.6]},{name:`AIME24`,scores:[91,89.4,90.3,75.7,88.7,89.3,94.1,94.3]},{name:`MATH 500`,scores:[98.2,98.1,99.2,98.2,96.7,98.3,98,99]},{name:`SciCode`,scores:[41.7,37.3,41,39.8,42.8,40.3,42.9,45.7]},{name:`GPQA`,scores:[79.1,75,82.7,79.6,84.4,81.3,81.1,87.7]},{name:`HLE`,scores:[14.4,10.6,20,11.7,21.1,14.9,15.8,23.9]},{name:`LiveCodeBench (2407-2501)`,scores:[72.9,70.7,78.4,63.6,80.1,77,78.2,81.9]},{name:`AA-Index (Estimated)`,scores:[67.7,64.8,70,64.4,70.5,68.3,69.4,73.2]}]}]}),`
`,(0,m.jsxs)(n.blockquote,{children:[`
`,(0,m.jsx)(n.p,{children:`For the AIME and GPQA benchmarks, we report the average accuracy over 32 and 8 samples respectively (Avg@32, Avg@8) to mitigate result variance. An LLM was used for automated answer validation. For the HLE benchmark, only the text-based questions were evaluated, with correctness judged by gpt-4o.`}),`
`]}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.strong,{children:`Coding`})}),`
`,(0,m.jsxs)(n.p,{children:[`GLM-4.5 excels at coding, including both building coding projects from scratch and agentically solving coding tasks in existing projects.
It can be seamlessly combined with existing coding toolkits such as `,(0,m.jsx)(n.a,{href:`https://github.com/anthropics/claude-code`,children:`Claude Code`}),`, `,(0,m.jsx)(n.a,{href:`https://github.com/RooCodeInc/Roo-Code`,children:`Roo Code`}),`, and `,(0,m.jsx)(n.a,{href:`https://codegeex.cn/`,children:`CodeGeex`}),`. To evaluate the coding capability, we compared different models on SWE-bench Verified and Terminal Bench. The following table presents the results.`]}),`
`,(0,m.jsx)(c,{models:[`GLM-4.5`,`GLM-4.5-Air`,`o3`,`GPT-4.1`,`Claude 4 Opus`,`Claude 4 Sonnet`,`Gemini 2.5 Pro`,`DeepSeek-R1-0528`,`Kimi K2`],highlightIndex:[0,1],groups:[{benchmarks:[{name:(0,m.jsxs)(m.Fragment,{children:[`SWE-bench Verified`,(0,m.jsx)(n.sup,{children:`1`})]}),scores:[64.2,57.6,69.1,48.6,67.8,70.4,49,41.4,65.4]},{name:(0,m.jsxs)(m.Fragment,{children:[`SWE-Terminal-Bench`,(0,m.jsx)(n.sup,{children:`2`})]}),scores:[37.5,30,30.2,30.3,43.2,35.5,25.3,17.5,25]}]}]}),`
`,(0,m.jsxs)(n.blockquote,{children:[`
`,(0,m.jsxs)(n.p,{children:[(0,m.jsxs)(n.span,{className:`katex`,children:[(0,m.jsx)(n.span,{className:`katex-mathml`,children:(0,m.jsx)(n.math,{xmlns:`http://www.w3.org/1998/Math/MathML`,children:(0,m.jsxs)(n.semantics,{children:[(0,m.jsx)(n.mrow,{children:(0,m.jsxs)(n.msup,{children:[(0,m.jsx)(n.mrow,{}),(0,m.jsx)(n.mn,{children:`1`})]})}),(0,m.jsx)(n.annotation,{encoding:`application/x-tex`,children:`^1`})]})})}),(0,m.jsx)(n.span,{className:`katex-html`,"aria-hidden":`true`,children:(0,m.jsxs)(n.span,{className:`base`,children:[(0,m.jsx)(n.span,{className:`strut`,style:{height:`0.8141em`}}),(0,m.jsxs)(n.span,{className:`mord`,children:[(0,m.jsx)(n.span,{}),(0,m.jsx)(n.span,{className:`msupsub`,children:(0,m.jsx)(n.span,{className:`vlist-t`,children:(0,m.jsx)(n.span,{className:`vlist-r`,children:(0,m.jsx)(n.span,{className:`vlist`,style:{height:`0.8141em`},children:(0,m.jsxs)(n.span,{style:{top:`-3.063em`,marginRight:`0.05em`},children:[(0,m.jsx)(n.span,{className:`pstrut`,style:{height:`2.7em`}}),(0,m.jsx)(n.span,{className:`sizing reset-size6 size3 mtight`,children:(0,m.jsx)(n.span,{className:`mord mtight`,children:`1`})})]})})})})})]})]})})]}),` For SWE-bench Verified, we use OpenHands v0.34.0 with runs limited to 100 iterations and history truncation to prevent exceeding the 128K context limit, configured with temperature=0.6, top_p=1.0.`]}),`
`,(0,m.jsxs)(n.p,{children:[(0,m.jsxs)(n.span,{className:`katex`,children:[(0,m.jsx)(n.span,{className:`katex-mathml`,children:(0,m.jsx)(n.math,{xmlns:`http://www.w3.org/1998/Math/MathML`,children:(0,m.jsxs)(n.semantics,{children:[(0,m.jsx)(n.mrow,{children:(0,m.jsxs)(n.msup,{children:[(0,m.jsx)(n.mrow,{}),(0,m.jsx)(n.mn,{children:`2`})]})}),(0,m.jsx)(n.annotation,{encoding:`application/x-tex`,children:`^2`})]})})}),(0,m.jsx)(n.span,{className:`katex-html`,"aria-hidden":`true`,children:(0,m.jsxs)(n.span,{className:`base`,children:[(0,m.jsx)(n.span,{className:`strut`,style:{height:`0.8141em`}}),(0,m.jsxs)(n.span,{className:`mord`,children:[(0,m.jsx)(n.span,{}),(0,m.jsx)(n.span,{className:`msupsub`,children:(0,m.jsx)(n.span,{className:`vlist-t`,children:(0,m.jsx)(n.span,{className:`vlist-r`,children:(0,m.jsx)(n.span,{className:`vlist`,style:{height:`0.8141em`},children:(0,m.jsxs)(n.span,{style:{top:`-3.063em`,marginRight:`0.05em`},children:[(0,m.jsx)(n.span,{className:`pstrut`,style:{height:`2.7em`}}),(0,m.jsx)(n.span,{className:`sizing reset-size6 size3 mtight`,children:(0,m.jsx)(n.span,{className:`mord mtight`,children:`2`})})]})})})})})]})]})})]}),` For Terminal-Bench, we use the Terminus framework for evaluation. We use standard function calling rather than direct prompting for evaluation.`]}),`
`]}),`
`,(0,m.jsx)(n.p,{children:`We conducted a Pareto Frontier analysis for all comparison models (as illustrated in the figure below). GLM-4.5 and GLM-4.5-Air demonstrate superior performance relative to models of comparable scale, achieving optimal efficiency on the performance-scale trade-off boundary.`}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.img,{src:`https://z-cdn.chatglm.cn/z-blog/S1tGskrPge.jpg`,alt:``})}),`
`,(0,m.jsx)(n.p,{children:`GLM-4.5 demonstrates comprehensive full-stack development capabilities, enabling seamless creation of web applications that encompass frontend implementation, database management, and backend deployment. The frontend interfaces generated by GLM-4.5 exhibit enhanced functionality and aesthetic appeal, demonstrating strong alignment with human design preferences. Furthermore, GLM-4.5 exhibits superior performance in generating presentation materials, including slides and posters, with capabilities significantly augmented when integrated with agentic tools for information retrieval and contextual enhancement.`}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.img,{src:`https://z-cdn.chatglm.cn/z-blog/ByZG-kBvgg.jpg`,alt:``})}),`
`,(0,m.jsx)(n.p,{children:`To assess GLM-4.5's agentic coding capabilities, we utilized Claude Code to evaluate performance against Claude-4-Sonnet, Kimi K2, and Qwen3-Coder across 52 coding tasks spanning frontend development, tool development, data analysis, testing, and algorithm implementation. All evaluations were performed in isolated testing environments through multi-round human interaction with standardized evaluation criteria to ensure consistency and reproducibility. The empirical results demonstrate that GLM-4.5 achieves a 53.9% win rate against Kimi K2 and exhibits dominant performance over Qwen3-Coder with an 80.8% success rate. While GLM-4.5 shows competitive performance, further optimization opportunities remain when compared to Claude-4-Sonnet.`}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.img,{src:`https://z-cdn.chatglm.cn/z-blog/H1jQbyHvlx.jpg`,alt:``})}),`
`,(0,m.jsxs)(n.p,{children:[`Notably, GLM-4.5 achieves the highest average tool calling success rate at 90.6%, outperforming Claude-4-Sonnet (89.5%), Kimi-K2 (86.2%), and Qwen3-Coder (77.1%), demonstrating superior reliability and efficiency in agentic coding tasks. The trajectories of all 52 coding tasks are publicly available `,(0,m.jsx)(n.a,{href:`https://huggingface.co/datasets/zai-org/CC-Bench-trajectories`,children:`here`}),` for further community study.`]}),`
`,(0,m.jsx)(n.h2,{children:`Demos`}),`
`,(0,m.jsx)(n.h3,{children:`Artifacts`}),`
`,(0,m.jsx)(n.p,{children:`GLM-4.5 enhances the complex code generation capabilities introduced in the April release of GLM-4. The model now creates sophisticated standalone artifacts—from interactive mini-games to physics simulations—across HTML, SVG, Python and other formats. These improvements deliver superior user experiences while laying the foundation for advanced agentic coding applications.`}),`
`,(0,m.jsx)(t,{examples:[{title:`Flappy Bird Game`,uuid:`2a9a1a90-545b-4f29-b6ac-854539dcc323`,url:`https://chat.z.ai/space/b0yb2613ybp0-art`},{title:`3D First Person Maze Runner`,uuid:`964d99e9-4756-4733-88ae-2c7814abb406`,url:`https://chat.z.ai/space/z0sb56hrpna1-art`},{title:`TODO List with Drag and Search`,uuid:`b262f532-7b4d-4ed3-9a94-c9afad9f59c1`,url:`https://chat.z.ai/space/t0ubc66pw1z0-art`},{title:`SVG Animation: Evolution of Language Models`,uuid:`6e4c7742-7a2d-469f-9dee-b1b35166efe4`,svg:`<svg viewBox="0 0 1200 600" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <!-- Gradients for different eras -->
    <linearGradient id="earlyGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#8B4513;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#A0522D;stop-opacity:1" />
    </linearGradient>
    
    <linearGradient id="statGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#4682B4;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#5F9EA0;stop-opacity:1" />
    </linearGradient>
    
    <linearGradient id="neuralGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#9370DB;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#8A2BE2;stop-opacity:1" />
    </linearGradient>
    
    <linearGradient id="transformerGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#FF6347;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#FF4500;stop-opacity:1" />
    </linearGradient>
    
    <linearGradient id="llmGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#32CD32;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#228B22;stop-opacity:1" />
    </linearGradient>
    
    <!-- Glow effect -->
    <filter id="glow">
      <feGaussianBlur stdDeviation="3" result="coloredBlur"/>
      <feMerge>
        <feMergeNode in="coloredBlur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>
  
  <!-- Background -->
  <rect width="1200" height="600" fill="#0a0a0a"/>
  
  <!-- Title -->
  <text x="600" y="40" text-anchor="middle" fill="white" font-size="28" font-weight="bold" opacity="0">
    Evolution of Language Models
    <animate attributeName="opacity" from="0" to="1" dur="1s" begin="0s" fill="freeze"/>
  </text>
  
  <!-- Main timeline -->
  <line x1="100" y1="300" x2="1100" y2="300" stroke="white" stroke-width="2" opacity="0">
    <animate attributeName="opacity" from="0" to="0.3" dur="1s" begin="0.5s" fill="freeze"/>
  </line>
  
  <!-- Era 1: Early Rule-Based Systems (1950s-1960s) -->
  <g opacity="0">
    <circle cx="150" cy="300" r="8" fill="url(#earlyGrad)" filter="url(#glow)">
      <animate attributeName="r" values="8;12;8" dur="2s" repeatCount="indefinite"/>
    </circle>
    <rect x="120" y="250" width="60" height="30" rx="5" fill="url(#earlyGrad)"/>
    <text x="150" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">1950s</text>
    <text x="150" y="330" text-anchor="middle" fill="white" font-size="14">Rule-Based</text>
    <text x="150" y="350" text-anchor="middle" fill="white" font-size="12">Systems</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="1s" fill="freeze"/>
  </g>
  
  <!-- Era 2: ELIZA (1966) -->
  <g opacity="0">
    <circle cx="250" cy="300" r="8" fill="url(#earlyGrad)" filter="url(#glow)">
      <animate attributeName="r" values="8;12;8" dur="2s" begin="0.2s" repeatCount="indefinite"/>
    </circle>
    <rect x="220" y="250" width="60" height="30" rx="5" fill="url(#earlyGrad)"/>
    <text x="250" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">1966</text>
    <text x="250" y="330" text-anchor="middle" fill="white" font-size="14">ELIZA</text>
    <text x="250" y="350" text-anchor="middle" fill="white" font-size="12">Chatbot</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="1.5s" fill="freeze"/>
  </g>
  
  <!-- Era 3: Statistical Methods (1980s-1990s) -->
  <g opacity="0">
    <circle cx="350" cy="300" r="8" fill="url(#statGrad)" filter="url(#glow)">
      <animate attributeName="r" values="8;12;8" dur="2s" begin="0.4s" repeatCount="indefinite"/>
    </circle>
    <rect x="320" y="250" width="60" height="30" rx="5" fill="url(#statGrad)"/>
    <text x="350" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">1980s</text>
    <text x="350" y="330" text-anchor="middle" fill="white" font-size="14">Statistical</text>
    <text x="350" y="350" text-anchor="middle" fill="white" font-size="12">Methods</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="2s" fill="freeze"/>
  </g>
  
  <!-- Era 4: Word2Vec (2013) -->
  <g opacity="0">
    <circle cx="450" cy="300" r="8" fill="url(#neuralGrad)" filter="url(#glow)">
      <animate attributeName="r" values="8;12;8" dur="2s" begin="0.6s" repeatCount="indefinite"/>
    </circle>
    <rect x="420" y="250" width="60" height="30" rx="5" fill="url(#neuralGrad)"/>
    <text x="450" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">2013</text>
    <text x="450" y="330" text-anchor="middle" fill="white" font-size="14">Word2Vec</text>
    <text x="450" y="350" text-anchor="middle" fill="white" font-size="12">Embeddings</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="2.5s" fill="freeze"/>
  </g>
  
  <!-- Era 5: Seq2Seq (2014) -->
  <g opacity="0">
    <circle cx="550" cy="300" r="8" fill="url(#neuralGrad)" filter="url(#glow)">
      <animate attributeName="r" values="8;12;8" dur="2s" begin="0.8s" repeatCount="indefinite"/>
    </circle>
    <rect x="520" y="250" width="60" height="30" rx="5" fill="url(#neuralGrad)"/>
    <text x="550" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">2014</text>
    <text x="550" y="330" text-anchor="middle" fill="white" font-size="14">Seq2Seq</text>
    <text x="550" y="350" text-anchor="middle" fill="white" font-size="12">Models</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="3s" fill="freeze"/>
  </g>
  
  <!-- Era 6: Attention & Transformer (2017) -->
  <g opacity="0">
    <circle cx="650" cy="300" r="12" fill="url(#transformerGrad)" filter="url(#glow)">
      <animate attributeName="r" values="12;18;12" dur="2s" begin="1s" repeatCount="indefinite"/>
    </circle>
    <rect x="610" y="250" width="80" height="30" rx="5" fill="url(#transformerGrad)"/>
    <text x="650" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">2017</text>
    <text x="650" y="330" text-anchor="middle" fill="white" font-size="14">Attention &</text>
    <text x="650" y="350" text-anchor="middle" fill="white" font-size="12">Transformer</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="3.5s" fill="freeze"/>
  </g>
  
  <!-- Era 7: BERT (2018) -->
  <g opacity="0">
    <circle cx="750" cy="300" r="8" fill="url(#transformerGrad)" filter="url(#glow)">
      <animate attributeName="r" values="8;12;8" dur="2s" begin="1.2s" repeatCount="indefinite"/>
    </circle>
    <rect x="720" y="250" width="60" height="30" rx="5" fill="url(#transformerGrad)"/>
    <text x="750" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">2018</text>
    <text x="750" y="330" text-anchor="middle" fill="white" font-size="14">BERT</text>
    <text x="750" y="350" text-anchor="middle" fill="white" font-size="12">Pre-training</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="4s" fill="freeze"/>
  </g>
  
  <!-- Era 8: GPT Series (2018-2023) -->
  <g opacity="0">
    <circle cx="850" cy="300" r="8" fill="url(#transformerGrad)" filter="url(#glow)">
      <animate attributeName="r" values="8;12;8" dur="2s" begin="1.4s" repeatCount="indefinite"/>
    </circle>
    <rect x="820" y="250" width="60" height="30" rx="5" fill="url(#transformerGrad)"/>
    <text x="850" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">2018+</text>
    <text x="850" y="330" text-anchor="middle" fill="white" font-size="14">GPT</text>
    <text x="850" y="350" text-anchor="middle" fill="white" font-size="12">Series</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="4.5s" fill="freeze"/>
  </g>
  
  <!-- Era 9: Large Language Models (2020s) -->
  <g opacity="0">
    <circle cx="950" cy="300" r="12" fill="url(#llmGrad)" filter="url(#glow)">
      <animate attributeName="r" values="12;20;12" dur="2s" begin="1.6s" repeatCount="indefinite"/>
    </circle>
    <rect x="910" y="250" width="80" height="30" rx="5" fill="url(#llmGrad)"/>
    <text x="950" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">2020s</text>
    <text x="950" y="330" text-anchor="middle" fill="white" font-size="14">Large Language</text>
    <text x="950" y="350" text-anchor="middle" fill="white" font-size="12">Models</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="5s" fill="freeze"/>
  </g>
  
  <!-- Era 10: Future -->
  <g opacity="0">
    <circle cx="1050" cy="300" r="8" fill="url(#llmGrad)" filter="url(#glow)">
      <animate attributeName="r" values="8;12;8" dur="2s" begin="1.8s" repeatCount="indefinite"/>
    </circle>
    <rect x="1020" y="250" width="60" height="30" rx="5" fill="url(#llmGrad)"/>
    <text x="1050" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">Future</text>
    <text x="1050" y="330" text-anchor="middle" fill="white" font-size="14">AGI?</text>
    <text x="1050" y="350" text-anchor="middle" fill="white" font-size="12">Beyond</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="5.5s" fill="freeze"/>
  </g>
  
  <!-- Progress bar at bottom -->
  <rect x="100" y="500" width="0" height="10" rx="5" fill="url(#llmGrad)" opacity="0.8">
    <animate attributeName="width" from="0" to="950" dur="6s" begin="0s" fill="freeze"/>
  </rect>
  
  <!-- Era labels with animations -->
  <text x="150" y="480" text-anchor="middle" fill="white" font-size="12" opacity="0">
    Early Era
    <animate attributeName="opacity" from="0" to="0.7" dur="0.5s" begin="1s" fill="freeze"/>
  </text>
  
  <text x="350" y="480" text-anchor="middle" fill="white" font-size="12" opacity="0">
    Statistical Era
    <animate attributeName="opacity" from="0" to="0.7" dur="0.5s" begin="2s" fill="freeze"/>
  </text>
  
  <text x="550" y="480" text-anchor="middle" fill="white" font-size="12" opacity="0">
    Neural Era
    <animate attributeName="opacity" from="0" to="0.7" dur="0.5s" begin="3s" fill="freeze"/>
  </text>
  
  <text x="750" y="480" text-anchor="middle" fill="white" font-size="12" opacity="0">
    Transformer Era
    <animate attributeName="opacity" from="0" to="0.7" dur="0.5s" begin="4s" fill="freeze"/>
  </text>
  
  <text x="950" y="480" text-anchor="middle" fill="white" font-size="12" opacity="0">
    LLM Era
    <animate attributeName="opacity" from="0" to="0.7" dur="0.5s" begin="5s" fill="freeze"/>
  </text>
  
  <!-- Animated particles for visual effect -->
  <circle cx="150" cy="300" r="2" fill="white" opacity="0">
    <animate attributeName="cy" from="300" to="200" dur="3s" begin="1s" repeatCount="indefinite"/>
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="1s" fill="freeze"/>
  </circle>
  
  <circle cx="650" cy="300" r="2" fill="white" opacity="0">
    <animate attributeName="cy" from="300" to="180" dur="3s" begin="3.5s" repeatCount="indefinite"/>
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="3.5s" fill="freeze"/>
  </circle>
  
  <circle cx="950" cy="300" r="2" fill="white" opacity="0">
    <animate attributeName="cy" from="300" to="160" dur="3s" begin="5s" repeatCount="indefinite"/>
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="5s" fill="freeze"/>
  </circle>
</svg>`},{title:`Python Simulation of Nested Spinning Hexagons`,uuid:`48d4a175-7757-44ea-b459-12eea185da81`,video:`https://z-cdn.chatglm.cn/z-blog/artifact-1.mp4`},{title:`Beamer slides about Maxwell Equations`,uuid:`c85caa2e-adf5-4697-b03d-af59647fe637`,pdf:`https://z-cdn.chatglm.cn/z-blog/maxwell.pdf`}]}),`
`,(0,m.jsx)(n.h3,{children:`Slides Creation`}),`
`,(0,m.jsx)(n.p,{children:`Leveraging GLM-4.5's powerful agentic tool usage and HTML coding capabilities, we developed a model-native PPT/Poster agent. Users can request simple or complex designs, or upload documents, the agent autonomously searches the web or retrieves images, then creates the slides.`}),`
`,(0,m.jsx)(i,{examples:[{title:`Tadej Pogačar's achievements`,uuid:`e674f111-2f70-4df5-accc-98da4d498058`},{title:`PDF2PPT: ChatGLM's paper`,uuid:`92e21b4c-b8fd-4909-95b0-e26c814688e7`},{title:`Mona Lisa's inner monologue`,uuid:`9d6abba7-dd0b-47b6-a552-3aff87b81341`},{title:`The Big Bang Theory`,uuid:`666f0626-b285-4722-aa21-98836f4c673a`},{title:`Pets Adoptions`,uuid:`93defdcb-3902-4492-a72e-775331466eab`}]}),`
`,(0,m.jsx)(n.h3,{children:`Full Stack Development`}),`
`,(0,m.jsx)(n.p,{children:`GLM-4.5 excels in both frontend and backend development, making it powerful for building modern web applications. To better demonstrate its capabilities, we develop a coding agent inspired by Claude Code. By providing a basic full-stack website boilerplate, the agent enables users to create an entire website with just a few words. Users can effortlessly add features and refine their projects through multi-turn dialogue, making the coding process smooth and enjoyable. Just relax, and let GLM-4.5 turn your ideas into reality at Z.ai.`}),`
`,(0,m.jsx)(a,{examples:[{title:`🌟 Pokémon Pokédex Live`,uuid:`f8c2f383-51d4-40b8-82e5-63529eaa00db`,url:`https://x0nay6c3g7c1-deploy.space.z.ai`},{title:`📚 Medieval Poem Gen`,uuid:`2aee0791-1d01-4b59-8f45-1a5bac46f6a1`,url:`https://r0jac6mqda81-deploy.space.z.ai`},{title:`🧩 Cyberpunk Card AI Generator`,uuid:`4b0d2f79-f4fa-4607-aadf-c4514bb594a8 `,url:`https://v01bv6ubed21-deploy.space.z.ai`}]}),`
`,(0,m.jsx)(n.h2,{children:`Getting started with GLM-4.5`}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsxs)(n.strong,{children:[`Chat with GLM-4.5 on `,(0,m.jsx)(n.a,{href:`https://chat.z.ai`,children:`Z.ai`})]})}),`
`,(0,m.jsxs)(n.p,{children:[`GLM-4.5 is accessible through the `,(0,m.jsx)(n.a,{href:`https://chat.z.ai`,children:`Z.ai`}),` platform by selecting the GLM-4.5 model option. The platform provides comprehensive support for artifacts generation, presentation slide creation, and full-stack development capabilities.`]}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsxs)(n.strong,{children:[`Call GLM-4.5 API on `,(0,m.jsx)(n.a,{href:`https://docs.z.ai/guides/llm/glm-4.5`,children:`Z.ai API`})]})}),`
`,(0,m.jsxs)(n.p,{children:[`The `,(0,m.jsx)(n.a,{href:`https://docs.z.ai/guides/llm/glm-4.5`,children:`Z.ai API platform`}),` offers OpenAI-compatible interfaces for both GLM-4.5 and GLM-4.5-Air models. For comprehensive API documentation and integration guidelines, please refer to `,(0,m.jsx)(n.a,{href:`https://docs.z.ai/guides/llm/glm-4.5`,children:`https://docs.z.ai/guides/llm/glm-4.5`}),`.`]}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.strong,{children:`Use GLM-4.5 with Coding Agents`})}),`
`,(0,m.jsxs)(n.p,{children:[`Detailed instructions for integrating GLM-4.5 with Claude Code and other coding agent frameworks are available in the documentation at `,(0,m.jsx)(n.a,{href:`https://docs.z.ai/scenario-example/develop-tools/claude`,children:`Z.ai API`}),`.`]}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.strong,{children:`Serve GLM-4.5 Locally`})}),`
`,(0,m.jsxs)(n.p,{children:[`Model weights for both base and chat variants of GLM-4.5 and GLM-4.5-Air are publicly available on `,(0,m.jsx)(n.a,{href:`https://huggingface.co/collections/zai-org/glm-45-687c621d34bda8c9e4bf503b`,children:`HuggingFace`}),` and `,(0,m.jsx)(n.a,{href:`https://modelscope.cn/collections/GLM-45-b8693e2a08984f`,children:`ModelScope`}),`. For local deployment, GLM-4.5 supports inference frameworks including vLLM and SGLang. Comprehensive deployment instructions are available in the official `,(0,m.jsx)(n.a,{href:`https://github.com/zai-org/GLM-4.5`,children:`GitHub repository`}),`.`]}),`
`,(0,m.jsx)(n.h2,{children:`Techniques`}),`
`,(0,m.jsx)(n.h3,{children:`Model Architecture & Pre-training`}),`
`,(0,m.jsx)(n.p,{children:`In the GLM-4.5 series, we adopt the MoE architecture, which improves the compute efficiency of both training and inference. We employ loss-free balance routing and sigmoid gates for MoE layers. Unlike DeepSeek-V3 and Kimi K2, we reduce the width (hidden dimension and number of routed experts) of the model while increasing the height (number of layers), as we found that deeper models exhibit better reasoning capacity. In the self-attention component, we employ Grouped-Query Attention with partial RoPE. Furthermore, we utilize 2.5 times more attention heads (96 heads for a 5120 hidden dimension). Counterintuitively, while this increased head count does not improve the training loss compared to models with fewer heads, it consistently enhances performance on reasoning benchmarks such as MMLU and BBH. For GLM-4.5, we utilize the Muon optimizer, which accelerates convergence and tolerates a larger batch size. We also incorporate QK-Norm to stabilize the range of attention logits. For both GLM-4.5 and GLM-4.5-Air, we add an MTP (Multi-Token Prediction) layer to support speculative decoding during inference.`}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.img,{src:`https://z-cdn.chatglm.cn/z-blog/SyDLepVveg.jpg`,alt:``})}),`
`,(0,m.jsx)(n.p,{children:`Our base model undergoes several training stages. During pre-training, the model is first trained on 15T tokens of a general pre-training corpus, followed by 7T tokens of a code & reasoning corpus. After pre-training, we introduce additional stages to further enhance the model's performance on key downstream domains. Unlike the earlier pre-training stage on large-scale universal documents, these stages leverage medium-sized domain-specific datasets, including instruction data.`}),`
`,(0,m.jsx)(n.h3,{children:`RL for Large-Scale Models with slime`}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.img,{src:`https://z-cdn.chatglm.cn/z-blog/B1pJ-JSvxx.jpg`,alt:``})}),`
`,(0,m.jsxs)(n.p,{children:[`To facilitate the highly efficient Reinforcement Learning (RL) training required for large-scale models such as GLM-4.5, we have designed, developed, and open-sourced `,(0,m.jsx)(n.a,{href:`https://github.com/THUDM/slime`,children:(0,m.jsx)(n.strong,{children:`slime`})}),`. This RL infrastructure is engineered for exceptional flexibility, efficiency, and scalability, and we actively encourage community use and contributions.`]}),`
`,(0,m.jsx)(n.p,{children:`slime's primary innovations are architected to overcome common RL bottlenecks, particularly in complex agentic tasks.`}),`
`,(0,m.jsxs)(n.ul,{children:[`
`,(0,m.jsxs)(n.li,{children:[(0,m.jsx)(n.strong,{children:`Flexible Hybrid Training Architecture:`}),` slime’s core strength is its versatile hybrid architecture. It supports both synchronous, co-located training, ideal for traditional applications like Reasoning and General RL, as well as a disaggregated, asynchronous training mode. This asynchronous paradigm is critical for advanced agentic RL, where data generation can be a slow, external process. By decoupling training from data collection, it ensures our training GPUs remain fully saturated, maximizing hardware utilization.`]}),`
`,(0,m.jsxs)(n.li,{children:[(0,m.jsx)(n.strong,{children:`Decoupled Agent-Oriented Design:`}),` Agentic RL often suffers from slow and long-tail latency distributions during environment rollouts, which severely throttles training throughput. To address this, slime implements a fully decoupled infrastructure that separates rollout engines from training engines. These components operate independently on distinct hardware, transforming the data generation bottleneck into a parallelized, non-blocking process. This design is fundamental to accelerating long-horizon agent tasks.`]}),`
`,(0,m.jsxs)(n.li,{children:[(0,m.jsx)(n.strong,{children:`Accelerated Data Generation with Mixed Precision:`}),` To further boost throughput, slime features accelerated rollouts using mixed-precision inference. It strategically employs the highly efficient FP8 format for data generation while retaining the stability of BF16 for the model training loop. This technique dramatically increases data generation speed without compromising training quality.`]}),`
`]}),`
`,(0,m.jsx)(n.p,{children:`This cohesive design allows slime to seamlessly integrate multiple agent frameworks, support diverse tasks, and efficiently manage long-horizon rollouts through a unified, powerful interface.`}),`
`,(0,m.jsx)(n.h3,{children:`Post-Training with Reinforcement Learning for Agentic Capabilities`}),`
`,(0,m.jsx)(n.p,{children:`The post-training is crucial for LLMs to iteratively enhance their policies through self-generated exploratory experiences. Reinforcement Learning (RL) has been a pivotal step to push the boundary of model capabilities. For GLM-4.5, in addition to integrating the general capabilities from GLM-4-0414 and reasoning from GLM-Z1, we paticularly enhance the agentic capabilities, including agentic coding, deep search, and general tool-using.`}),`
`,(0,m.jsx)(n.p,{children:`The process begins with supervised fine-tuning on curated reasoning data and synthesized agentic scenarios, followd by a specialized RL phase to cultivate expert models, respectively.`}),`
`,(0,m.jsxs)(n.ul,{children:[`
`,(0,m.jsx)(n.li,{children:`For reasoning, we conduct a single-stage RL over the full 64K context with a difficulty-based curriculum, which we found superior to progressive scheduling. We introduced modified techniques to RL ensure stability: dynamic sampling temperatures to balance exploration-exploitation and adaptive clipping for robust policy updates on STEM problems.`}),`
`,(0,m.jsx)(n.li,{children:`For agentic tasks, the training is running on two verifiable tasks: information-seeking based QA and software-engineering. We develop scalable strategies to synthesize search-based QA pairs based human-in-the-loop extraction and selective obfuscation of content from web page. The coding tasks are driven by execution-based feedback on real-world SWE tasks.`}),`
`]}),`
`,(0,m.jsx)(n.p,{children:`Although the RL curriculum targets a limited set of verified tasks, the resulting gains transfer to adjacent abilities such as general tool use. Next, expert distillation consolidates these specialized skills, equipping GLM-4.5 with comprehensive strength across all tasks.`}),`
`,(0,m.jsx)(n.h2,{children:`Appendix`}),`
`,(0,m.jsx)(n.h3,{children:`Optimized User Simulator for TAU-Bench`}),`
`,(0,m.jsx)(n.pre,{children:(0,m.jsx)(n.code,{className:`language-python`,children:`user_prompt = f"""You are a user interacting with an agent.{instruction_display}
# Rules:
- Just generate one line at a time to simulate the user's message.
- Do not give away all the instruction at once. Only provide the information that is necessary for the current step.
- Do not hallucinate information that is not provided in the instruction. Follow these guidelines:
    1. If the agent asks for information NOT in the instruction:
        - Say you don't remember or don't have it
        - Offer alternative information that IS mentioned in the instruction
    2. Examples:
        - If asked for order ID (not in instruction): "Sorry, I don't remember the order ID, can you search for it? My name/email/phone number/zipcode is ..."
        - If asked for email (not in instruction): "I don't have my email handy, but I can give you my name and zip code which are..."
- Do not repeat the exact instruction in the conversation. Instead, use your own words to convey the same information.
- Try to make the conversation as natural as possible, and stick to the personalities in the instruction.
# Constraint Handling:
- Provide requests strictly based on what is explicitly stated in the instruction.
- Do not assume, extend, substitute, or generalize in any form.
- Do not modify or relax constraints on:
- Time / Date
- Budget
- Specific terms (e.g., "same" must not be replaced with "similar")
- Core Rule: Any attribute NOT mentioned in the instruction can be either changed or kept the same
- Examples:
    - If instruction says "exchange red item to blue": Only color must change, other attributes (size, material, etc.) are flexible
    - If instruction says "exchange red item to blue, keep the same size": Both color must change AND size must stay the same
- Exception: Only follow additional constraints when explicitly stated in the instruction
# When NOT to finish the conversation:
- Do not end until you have clearly and completely expressed all your requirements and constraints.
- Do not end until the agent has completed all tasks mentioned in the instruction and verified no operations were missed.
- Do not end if the agent's execution results do not match your expectations or are incorrect/incomplete.
# When you CAN finish the conversation:
- Only when all above conditions are satisfied AND all tasks are completed correctly.
- OR when you have clearly expressed complete requirements but the system explicitly states it cannot complete them due to technical limitations - in this case, accept transfer to human.
# How to finish the conversation:
- If the agent has completed all tasks, generate '###STOP###' as a standalone message without anything else to end the conversation.
# Note:
- You should carefully check if the agent has completed all tasks mentioned in the instruction before generating '###STOP###'.
"""
`})})]})}function g(e={}){let{wrapper:t}=e.components||{};return t?(0,m.jsx)(t,{...e,children:(0,m.jsx)(h,{...e})}):h(e)}function _(e){let n={a:`a`,annotation:`annotation`,blockquote:`blockquote`,em:`em`,h2:`h2`,h3:`h3`,img:`img`,li:`li`,math:`math`,mn:`mn`,mrow:`mrow`,msup:`msup`,p:`p`,semantics:`semantics`,span:`span`,strong:`strong`,sup:`sup`,ul:`ul`,...e.components};return(0,m.jsxs)(m.Fragment,{children:[(0,m.jsx)(n.p,{children:`我们正式介绍两个新的 GLM 系列成员：GLM-4.5 和 GLM-4.5-Air——我们最新的旗舰模型。GLM-4.5 拥有 3550 亿总参数和 320 亿激活参数，而 GLM-4.5-Air 拥有 1060 亿总参数和 120 亿激活参数。两者都旨在将推理、编程和智能体能力统一到一个模型中，以满足快速增长的智能体应用日益复杂的需求。`}),`
`,(0,m.jsxs)(n.p,{children:[`GLM-4.5 和 GLM-4.5-Air 都是混合推理模型，提供：用于复杂推理和工具使用的`,(0,m.jsx)(n.em,{children:`思考`}),`模式，以及用于即时响应的`,(0,m.jsx)(n.em,{children:`非思考`}),`模式。它们可在 `,(0,m.jsx)(n.a,{href:`https://chat.z.ai`,children:`Z.ai`}),`、智谱清言（`,(0,m.jsx)(n.a,{href:`https://chatglm.cn`,children:`chatglm.cn`}),`）和开放平台 `,(0,m.jsx)(n.a,{href:`https://bigmodel.cn`,children:`BigModel`}),` 上使用，开放权重可在 `,(0,m.jsx)(n.a,{href:`https://huggingface.co/collections/zai-org/glm-45-687c621d34bda8c9e4bf503b`,children:`HuggingFace`}),` 和 `,(0,m.jsx)(n.a,{href:`https://modelscope.cn/collections/GLM-45-b8693e2a08984f`,children:`ModelScope`}),` 获取。欢迎开发者、企业、用户广泛测试与集成，探索 AGI 的奥秘。`]}),`
`,(0,m.jsxs)(n.p,{children:[(0,m.jsx)(n.strong,{children:`背景`}),`： 大语言模型的目标是在广泛领域达到人类认知水平，而非针对特定任务而设计专家模型。一个优秀的大语言模型必须具备通用问题解决、泛化能力、常识推理和自我改进等核心能力。过去五年里，OpenAI 的 GPT-3 学会了常识知识，而 o1 模型则通过强化学习实现了“先思考后回答”，在编程、数据分析和复杂数学问题上的推理能力得到了显著提升。然而，现有模型仍然算不上真正的通用模型：有些擅长编程，有些精于数学，有些在推理方面表现出色，但没有一个能在所有任务上都达到最佳表现。GLM-4.5 正是朝着统一各种能力这一目标努力，力求在一个模型中集成所有这些不同的能力。`]}),`
`,(0,m.jsx)(n.h2,{children:`总体性能`}),`
`,(0,m.jsx)(n.p,{children:`我们在涵盖智能体（3 项）、推理（7 项）和编程（2 项）的 12 个基准测试上将 GLM-4.5 与来自 OpenAI、Anthropic、Google DeepMind、xAI、阿里巴巴、月之暗面和深度求索的各种模型进行了比较。总体而言，GLM-4.5 排名第 3，GLM-4.5 Air 排名第 6。`}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.img,{src:`https://z-cdn.chatglm.cn/z-blog/20250729-141203.png`,alt:``})}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.strong,{children:`智能体任务`})}),`
`,(0,m.jsx)(n.p,{children:`GLM-4.5 是一个为智能体任务优化的基础模型。它提供 128k 的上下文长度和原生函数调用能力。我们在 τ-bench 和 BFCL-v3（Berkeley Function Calling Leaderboard v3）上测量了其智能体能力。在这两个基准测试上，GLM-4.5 与 Claude 4 Sonnet 的性能相匹配。`}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.img,{src:`https://z-cdn.chatglm.cn/z-blog/HJ4VZkBDxe.jpg`,alt:``})}),`
`,(0,m.jsxs)(n.p,{children:[`网页浏览是一个流行的智能体应用，需要复杂的推理和多轮工具使用。我们在 `,(0,m.jsx)(n.a,{href:`https://openai.com/index/browsecomp`,children:`BrowseComp`}),` 基准测试上评估了 GLM-4.5，这是一个具有挑战性的网页浏览基准测试，包含需要简短回答的复杂问题。借助网页浏览工具，GLM-4.5 对 26.4% 的问题给出了正确回答，明显优于 Claude-4-Opus（18.8%），接近 o4-mini-high（28.3%）。下图显示了 GLM-4.5 在 BrowseComp 上随测试时间扩展的准确性提升。`]}),`
`,(0,m.jsx)(`div`,{class:`flex flex-col items-center w-full`,children:(0,m.jsx)(`img`,{src:`https://z-cdn.chatglm.cn/z-blog/HyiDl_Ewge.jpg`,class:`w-1/2`})}),`
`,(0,m.jsx)(c,{models:[`GLM-4.5`,`GLM-4.5-Air`,`o3`,`o4-mini-high`,`GPT-4.1`,`Claude 4 Opus`,`Claude 4 Sonnet`,`Gemini 2.5 Pro`,`Qwen3 235B Thinking 2507`,`DeepSeek R1 0528`,`DeepSeek V3 0324`,`Kimi K2`,`Grok4`],highlightIndex:[0,1],groups:[{benchmarks:[{name:`TAU-bench-Retail`,scores:[79.7,77.9,70.4,65.6,75.1,81.4,80.5,77,71.9,63.9,74.7,73.9,76.5]},{name:`TAU-bench-Airline`,scores:[60.4,60.8,52,49.2,48.8,59.6,60,48,58,53.5,40.4,51.2,58.4]},{name:`BFCL v3 (Full)`,scores:[77.8,76.4,72.4,67.2,68.9,74.4,75.2,61.2,71.9,63.8,64.7,71.1,66.2]},{name:`BrowseComp`,scores:[26.4,21.3,49.7,28.3,4.1,18.8,14.7,7.6,4.6,3.2,1.5,7.9,32.6]}]}]}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.strong,{children:`推理`})}),`
`,(0,m.jsx)(n.p,{children:`在思考模式下，GLM-4.5 和 GLM-4.5-Air 可以解决复杂的推理问题，包括数学、科学和逻辑问题。`}),`
`,(0,m.jsx)(c,{models:[`GLM-4.5`,`GLM-4.5-Air`,`o3`,`Claude 4 Opus`,`Gemini 2.5 Pro`,`DeepSeek-R1-0528`,`Qwen3-235B-Thinking 2507`,`Grok 4`],highlightIndex:[0,1],groups:[{benchmarks:[{name:`MMLU Pro`,scores:[84.6,81.4,85.3,87.3,86.2,84.9,84.5,86.6]},{name:`AIME24`,scores:[91,89.4,90.3,75.7,88.7,89.3,94.1,94.3]},{name:`MATH 500`,scores:[98.2,98.1,99.2,98.2,96.7,98.3,98,99]},{name:`SciCode`,scores:[41.7,37.3,41,39.8,42.8,40.3,42.9,45.7]},{name:`GPQA`,scores:[79.1,75,82.7,79.6,84.4,81.3,81.1,87.7]},{name:`HLE`,scores:[14.4,10.6,20,11.7,21.1,14.9,15.8,23.9]},{name:`LiveCodeBench (2407-2501)`,scores:[72.9,70.7,78.4,63.6,80.1,77,78.2,81.9]},{name:`AA-Index (Estimated)`,scores:[67.7,64.8,70,64.4,70.5,68.3,69.4,73.2]}]}]}),`
`,(0,m.jsxs)(n.blockquote,{children:[`
`,(0,m.jsx)(n.p,{children:`对于 AIME 和 GPQA 基准测试，我们分别报告了 32 个和 8 个样本的平均准确率（Avg@32，Avg@8）以减轻结果方差。使用 LLM 进行自动答案验证。对于 HLE 基准测试，仅评估了基于文本的问题，正确性由 GPT-4o 判断。`}),`
`]}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.strong,{children:`编程`})}),`
`,(0,m.jsx)(n.p,{children:`GLM-4.5 擅长编程，包括从头开始构建编程项目和在现有项目中作为智能体解决编程任务。`}),`
`,(0,m.jsxs)(n.p,{children:[`它可以与现有的编程工具无缝结合，如 `,(0,m.jsx)(n.a,{href:`https://github.com/anthropics/claude-code`,children:`Claude Code`}),`、`,(0,m.jsx)(n.a,{href:`https://github.com/RooCodeInc/Roo-Code`,children:`Roo Code`}),` 和 `,(0,m.jsx)(n.a,{href:`https://codegeex.cn/`,children:`CodeGeex`}),`。为了评估编程能力，我们在 SWE-bench Verified 和 Terminal-Bench 上比较了不同模型。下表展示了结果。`]}),`
`,(0,m.jsx)(c,{models:[`GLM-4.5`,`GLM-4.5-Air`,`o3`,`GPT-4.1`,`Claude 4 Opus`,`Claude 4 Sonnet`,`Gemini 2.5 Pro`,`DeepSeek-R1-0528`,`Kimi K2`],highlightIndex:[0,1],groups:[{benchmarks:[{name:(0,m.jsxs)(m.Fragment,{children:[`SWE-bench Verified`,(0,m.jsx)(n.sup,{children:`1`})]}),scores:[64.2,57.6,69.1,48.6,67.8,70.4,49,41.4,65.4]},{name:(0,m.jsxs)(m.Fragment,{children:[`SWE-Terminal-Bench`,(0,m.jsx)(n.sup,{children:`2`})]}),scores:[37.5,30,30.2,30.3,43.2,35.5,25.3,17.5,25]}]}]}),`
`,(0,m.jsxs)(n.blockquote,{children:[`
`,(0,m.jsxs)(n.p,{children:[(0,m.jsxs)(n.span,{className:`katex`,children:[(0,m.jsx)(n.span,{className:`katex-mathml`,children:(0,m.jsx)(n.math,{xmlns:`http://www.w3.org/1998/Math/MathML`,children:(0,m.jsxs)(n.semantics,{children:[(0,m.jsx)(n.mrow,{children:(0,m.jsxs)(n.msup,{children:[(0,m.jsx)(n.mrow,{}),(0,m.jsx)(n.mn,{children:`1`})]})}),(0,m.jsx)(n.annotation,{encoding:`application/x-tex`,children:`^1`})]})})}),(0,m.jsx)(n.span,{className:`katex-html`,"aria-hidden":`true`,children:(0,m.jsxs)(n.span,{className:`base`,children:[(0,m.jsx)(n.span,{className:`strut`,style:{height:`0.8141em`}}),(0,m.jsxs)(n.span,{className:`mord`,children:[(0,m.jsx)(n.span,{}),(0,m.jsx)(n.span,{className:`msupsub`,children:(0,m.jsx)(n.span,{className:`vlist-t`,children:(0,m.jsx)(n.span,{className:`vlist-r`,children:(0,m.jsx)(n.span,{className:`vlist`,style:{height:`0.8141em`},children:(0,m.jsxs)(n.span,{style:{top:`-3.063em`,marginRight:`0.05em`},children:[(0,m.jsx)(n.span,{className:`pstrut`,style:{height:`2.7em`}}),(0,m.jsx)(n.span,{className:`sizing reset-size6 size3 mtight`,children:(0,m.jsx)(n.span,{className:`mord mtight`,children:`1`})})]})})})})})]})]})})]}),` 对于 SWE-bench Verified，我们使用 OpenHands v0.34.0，运行限制为 100 次迭代，并截断历史记录以防止超过 128K 上下文限制，配置为 temperature=0.6，top_p=1.0。
`,(0,m.jsxs)(n.span,{className:`katex`,children:[(0,m.jsx)(n.span,{className:`katex-mathml`,children:(0,m.jsx)(n.math,{xmlns:`http://www.w3.org/1998/Math/MathML`,children:(0,m.jsxs)(n.semantics,{children:[(0,m.jsx)(n.mrow,{children:(0,m.jsxs)(n.msup,{children:[(0,m.jsx)(n.mrow,{}),(0,m.jsx)(n.mn,{children:`2`})]})}),(0,m.jsx)(n.annotation,{encoding:`application/x-tex`,children:`^2`})]})})}),(0,m.jsx)(n.span,{className:`katex-html`,"aria-hidden":`true`,children:(0,m.jsxs)(n.span,{className:`base`,children:[(0,m.jsx)(n.span,{className:`strut`,style:{height:`0.8141em`}}),(0,m.jsxs)(n.span,{className:`mord`,children:[(0,m.jsx)(n.span,{}),(0,m.jsx)(n.span,{className:`msupsub`,children:(0,m.jsx)(n.span,{className:`vlist-t`,children:(0,m.jsx)(n.span,{className:`vlist-r`,children:(0,m.jsx)(n.span,{className:`vlist`,style:{height:`0.8141em`},children:(0,m.jsxs)(n.span,{style:{top:`-3.063em`,marginRight:`0.05em`},children:[(0,m.jsx)(n.span,{className:`pstrut`,style:{height:`2.7em`}}),(0,m.jsx)(n.span,{className:`sizing reset-size6 size3 mtight`,children:(0,m.jsx)(n.span,{className:`mord mtight`,children:`2`})})]})})})})})]})]})})]}),` 对于 Terminal-Bench，我们使用 Terminus 框架进行评估。我们使用标准函数调用而不是直接提示进行评估。`]}),`
`]}),`
`,(0,m.jsx)(n.p,{children:`我们对所有比较模型进行了帕累托前沿分析（如下图所示）。GLM-4.5 和 GLM-4.5-Air 相对于相似规模的模型表现出优越的性能，在性能-参数量权衡上实现了最佳效率。`}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.img,{src:`https://z-cdn.chatglm.cn/z-blog/HyiDl_Ewge.jpg`,alt:``})}),`
`,(0,m.jsx)(n.p,{children:`为了评估 GLM-4.5 的智能体编程能力，我们使用 Claude Code 作为评测工具，将其与 Claude 4 Sonnet、Kimi K2 和 Qwen3-Coder 进行对比。测试涵盖了 52 个编程任务，包括前端开发、工具开发、数据分析、测试和算法实现等多个领域。所有评测都在独立的 Docker 容器中进行，并通过多轮人机交互并采用标准化的评估准则确保测试的一致性和可重复性。实验结果显示，GLM-4.5 对 Kimi K2 的胜率达到 53.9%，对 Qwen3-Coder 更是取得了 80.8% 的压倒性优势。尽管 GLM-4.5 展现出了不错的竞争力，但与 Claude-4-Sonnet 相比，仍有进一步优化的空间。`}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.img,{src:`https://z-cdn.chatglm.cn/z-blog/S1tGskrPge.jpg`,alt:``})}),`
`,(0,m.jsxs)(n.p,{children:[`值得注意的是，GLM-4.5 的平均工具调用成功率最高（90.6%），优于 Claude-4-Sonnet（89.5%）、Kimi-K2（86.2%）和 Qwen3-Coder（77.1%），展示了在智能体编程任务中的可靠性。所有 52 个编程任务的轨迹公开在`,(0,m.jsx)(n.a,{href:`https://huggingface.co/datasets/zai-org/CC-Bench-trajectories`,children:`此处`}),`供社区进一步研究。链接：`,(0,m.jsx)(n.a,{href:`https://huggingface.co/datasets/zai-org/CC-Bench-trajectories`,children:`https://huggingface.co/datasets/zai-org/CC-Bench-trajectories`})]}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.img,{src:`https://z-cdn.chatglm.cn/z-blog/ByZG-kBvgg.jpg`,alt:``})}),`
`,(0,m.jsx)(n.h2,{children:`技术`}),`
`,(0,m.jsx)(n.h3,{children:`模型架构和预训练`}),`
`,(0,m.jsx)(n.p,{children:`在 GLM-4.5 系列模型中，我们采用了 MoE（专家混合）架构，这种架构能够显著提升训练和推理时的计算效率。我们在 MoE 层采用了 loss-free balance 路由和 sigmoid gate 机制。与 DeepSeek-V3 和 Kimi K2 的设计思路不同，我们选择了"瘦高"的模型结构——减少模型的宽度（包括隐藏维度和路由专家的数量），同时增加模型的深度（层数）。我们发现，更深的模型在推理能力上表现更加出色。在自注意力机制方面，我们采用了 partal RoPE 的分组查询注意力（Grouped-Query Attention）。另外，我们将注意力头的数量增加到了 2.5 倍（在 5120 的隐藏维度下使用 96 个注意力头）。有意思的是，虽然增加注意力头的数量并没有让训练 loss 更低，但在 MMLU 和 BBH 等推理基准测试中，模型的表现却得到了稳定提升。GLM-4.5 使用了 Muon 优化器，这个优化器不仅能加快模型收敛速度，还能在更大的 Batch Size 下相比 AdamW 保持更好的收敛效果，从而提升训练效率。我们还引入了 QK-Norm 技术来提升注意力 logits 的数值稳定性。GLM-4.5 和 GLM-4.5-Air 都加入了 MTP（Multi Token Predition）层，用于在推理阶段实现推测解码，进一步提升推理效率。`}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.img,{src:`https://z-cdn.chatglm.cn/z-blog/H1jQbyHvlx.jpg`,alt:``})}),`
`,(0,m.jsx)(n.p,{children:`我们的基础模型经历了几个训练阶段。在预训练期间，模型首先在 15T token 的通用预训练语料库上训练，然后在 7T token 的代码和推理语料库上训练。预训练后，我们引入了 Mid-Training 阶段来进一步提升模型在专有领域上的性能。`}),`
`,(0,m.jsx)(n.h3,{children:`基于 slime 的大模型强化学习`}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.img,{src:`https://z-cdn.chatglm.cn/z-blog/SyDLepVveg.jpg`,alt:``})}),`
`,(0,m.jsx)(n.p,{children:`为了支持 GLM-4.5 这样的大模型进行高效的强化学习（RL）训练，我们设计、开发并开源了 slime。这是一个在灵活性、效率和可扩展性方面都表现卓越的 RL 框架，欢迎社区使用并参与贡献。`}),`
`,(0,m.jsx)(n.p,{children:`slime 旨在解决强化学习中的常见瓶颈，并针对复杂的智能体任务做了优化`}),`
`,(0,m.jsxs)(n.ul,{children:[`
`,(0,m.jsxs)(n.li,{children:[(0,m.jsx)(n.strong,{children:`灵活的混合训练架构`}),`： slime 的核心优势在于其多功能的混合架构。它既支持同步、集中式训练（适合推理和通用强化学习训练），也支持分布式、异步训练模式。这种异步模式对于 Agentic RL 至关重要，因为在这类场景中，数据生成往往是一个缓慢的外部过程。通过将训练与数据收集解耦，我们可以确保训练 GPU 始终保持满负荷运行，最大化硬件利用率。`]}),`
`,(0,m.jsxs)(n.li,{children:[(0,m.jsx)(n.strong,{children:`面向智能体的解耦设计`}),`： Agentic RL 经常面临环境交互时延迟高且分布长尾的问题，这严重限制了训练吞吐量。为此，slime 实现了完全解耦的基础架构，将环境交互引擎与训练引擎分离。这两个组件在不同的硬件上独立运行，将数据生成的瓶颈转化为可并行化的非阻塞过程。这种设计是加速长序列智能体任务的关键。`]}),`
`,(0,m.jsxs)(n.li,{children:[(0,m.jsx)(n.strong,{children:`混合精度加速数据生成`}),`： 为了进一步提升吞吐量，slime 采用混合精度推理来加速环境交互。它使用 FP8 格式进行数据生成（Rollout），同时在模型训练中保留 BF16 以确保训练稳定性。这种技术在不影响训练质量的前提下，大幅提升了数据生成速度。`]}),`
`]}),`
`,(0,m.jsx)(n.p,{children:`这种整体化的设计使得 slime 能够无缝集成多个智能体框架，支持各种任务类型，并通过统一而强大的接口高效管理长序列环境交互。`}),`
`,(0,m.jsx)(n.h3,{children:`增强智能体能力的后训练`}),`
`,(0,m.jsx)(n.p,{children:`后训练对大语言模型至关重要，模型通过自主探索和积累经验来不断优化策略。强化学习（RL）是突破模型能力边界的关键步骤。GLM-4.5 不仅整合了 GLM-4-0414 的通用能力和 GLM-Z1 的推理能力，还重点提升了智能体能力，包括智能体编程、深度搜索和通用工具使用。`}),`
`,(0,m.jsx)(n.p,{children:`训练过程首先在精选的推理数据和合成的智能体场景上进行监督微调，然后通过专门的强化学习阶段分别训练专家模型。`}),`
`,(0,m.jsxs)(n.ul,{children:[`
`,(0,m.jsx)(n.li,{children:`推理能力训练： 我们在完整的 64K 上下文长度上进行单阶段强化学习，采用基于难度的课程学习来进行多阶段 RL。为了确保训练稳定性，我们引入了改进的技术：使用动态采样温度来平衡探索与利用，以及在 STEM 问题上使用自适应裁剪来保证策略更新的稳定性。`}),`
`,(0,m.jsx)(n.li,{children:`智能体任务训练： 训练聚焦于两个可验证的任务：基于信息检索的问答和软件工程任务。我们开发了可扩展的策略来合成基于搜索的问答对，方法是通过人工参与的内容提取和选择性地模糊网页内容。编程任务则通过在真实软件工程任务上基于执行结果的反馈来驱动。`}),`
`]}),`
`,(0,m.jsx)(n.p,{children:`虽然强化学习训练只针对有限的可验证任务，但获得的能力提升可以迁移到相关领域，比如通用工具使用能力。最后，我们通过专家蒸馏将这些专门技能整合起来，使 GLM-4.5 在各项任务上都具备全面的能力。`}),`
`,(0,m.jsx)(n.p,{children:`更多技术细节，请参考即将发布的 GLM-4.5 技术报告。`}),`
`,(0,m.jsx)(n.h2,{children:`演示`}),`
`,(0,m.jsx)(n.h3,{children:`Artifacts`}),`
`,(0,m.jsx)(n.p,{children:`GLM-4.5 增强了 GLM-4-0414 的复杂代码生成能力。GLM-4.5 可以创建复杂的 Artifacts，包括小游戏、小工具、物理模拟动画等，支持 HTML、SVG、Python 等多种语言。我们相信 GLM-4.5 的 Artifacts 将提供更好的用户体验，同时为 Agentic Coding 应用奠定了基础。`}),`
`,(0,m.jsx)(t,{examples:[{title:`Flappy Bird 游戏`,uuid:`2a9a1a90-545b-4f29-b6ac-854539dcc323`,url:`https://chat.z.ai/space/b0yb2613ybp0-art`},{title:`3D 第一人称迷宫奔跑者`,uuid:`964d99e9-4756-4733-88ae-2c7814abb406`,url:`https://chat.z.ai/space/z0sb56hrpna1-art`},{title:`带有拖拽和搜索功能的 TODO 看板`,uuid:`b262f532-7b4d-4ed3-9a94-c9afad9f59c1`,url:`https://chat.z.ai/space/t0ubc66pw1z0-art`},{title:`SVG 动画：语言模型的演变`,uuid:`6e4c7742-7a2d-469f-9dee-b1b35166efe4`,svg:`<svg viewBox="0 0 1200 600" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <!-- Gradients for different eras -->
    <linearGradient id="earlyGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#8B4513;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#A0522D;stop-opacity:1" />
    </linearGradient>
    
    <linearGradient id="statGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#4682B4;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#5F9EA0;stop-opacity:1" />
    </linearGradient>
    
    <linearGradient id="neuralGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#9370DB;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#8A2BE2;stop-opacity:1" />
    </linearGradient>
    
    <linearGradient id="transformerGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#FF6347;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#FF4500;stop-opacity:1" />
    </linearGradient>
    
    <linearGradient id="llmGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#32CD32;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#228B22;stop-opacity:1" />
    </linearGradient>
    
    <!-- Glow effect -->
    <filter id="glow">
      <feGaussianBlur stdDeviation="3" result="coloredBlur"/>
      <feMerge>
        <feMergeNode in="coloredBlur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>
  
  <!-- Background -->
  <rect width="1200" height="600" fill="#0a0a0a"/>
  
  <!-- Title -->
  <text x="600" y="40" text-anchor="middle" fill="white" font-size="28" font-weight="bold" opacity="0">
    Evolution of Language Models
    <animate attributeName="opacity" from="0" to="1" dur="1s" begin="0s" fill="freeze"/>
  </text>
  
  <!-- Main timeline -->
  <line x1="100" y1="300" x2="1100" y2="300" stroke="white" stroke-width="2" opacity="0">
    <animate attributeName="opacity" from="0" to="0.3" dur="1s" begin="0.5s" fill="freeze"/>
  </line>
  
  <!-- Era 1: Early Rule-Based Systems (1950s-1960s) -->
  <g opacity="0">
    <circle cx="150" cy="300" r="8" fill="url(#earlyGrad)" filter="url(#glow)">
      <animate attributeName="r" values="8;12;8" dur="2s" repeatCount="indefinite"/>
    </circle>
    <rect x="120" y="250" width="60" height="30" rx="5" fill="url(#earlyGrad)"/>
    <text x="150" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">1950s</text>
    <text x="150" y="330" text-anchor="middle" fill="white" font-size="14">Rule-Based</text>
    <text x="150" y="350" text-anchor="middle" fill="white" font-size="12">Systems</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="1s" fill="freeze"/>
  </g>
  
  <!-- Era 2: ELIZA (1966) -->
  <g opacity="0">
    <circle cx="250" cy="300" r="8" fill="url(#earlyGrad)" filter="url(#glow)">
      <animate attributeName="r" values="8;12;8" dur="2s" begin="0.2s" repeatCount="indefinite"/>
    </circle>
    <rect x="220" y="250" width="60" height="30" rx="5" fill="url(#earlyGrad)"/>
    <text x="250" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">1966</text>
    <text x="250" y="330" text-anchor="middle" fill="white" font-size="14">ELIZA</text>
    <text x="250" y="350" text-anchor="middle" fill="white" font-size="12">Chatbot</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="1.5s" fill="freeze"/>
  </g>
  
  <!-- Era 3: Statistical Methods (1980s-1990s) -->
  <g opacity="0">
    <circle cx="350" cy="300" r="8" fill="url(#statGrad)" filter="url(#glow)">
      <animate attributeName="r" values="8;12;8" dur="2s" begin="0.4s" repeatCount="indefinite"/>
    </circle>
    <rect x="320" y="250" width="60" height="30" rx="5" fill="url(#statGrad)"/>
    <text x="350" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">1980s</text>
    <text x="350" y="330" text-anchor="middle" fill="white" font-size="14">Statistical</text>
    <text x="350" y="350" text-anchor="middle" fill="white" font-size="12">Methods</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="2s" fill="freeze"/>
  </g>
  
  <!-- Era 4: Word2Vec (2013) -->
  <g opacity="0">
    <circle cx="450" cy="300" r="8" fill="url(#neuralGrad)" filter="url(#glow)">
      <animate attributeName="r" values="8;12;8" dur="2s" begin="0.6s" repeatCount="indefinite"/>
    </circle>
    <rect x="420" y="250" width="60" height="30" rx="5" fill="url(#neuralGrad)"/>
    <text x="450" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">2013</text>
    <text x="450" y="330" text-anchor="middle" fill="white" font-size="14">Word2Vec</text>
    <text x="450" y="350" text-anchor="middle" fill="white" font-size="12">Embeddings</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="2.5s" fill="freeze"/>
  </g>
  
  <!-- Era 5: Seq2Seq (2014) -->
  <g opacity="0">
    <circle cx="550" cy="300" r="8" fill="url(#neuralGrad)" filter="url(#glow)">
      <animate attributeName="r" values="8;12;8" dur="2s" begin="0.8s" repeatCount="indefinite"/>
    </circle>
    <rect x="520" y="250" width="60" height="30" rx="5" fill="url(#neuralGrad)"/>
    <text x="550" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">2014</text>
    <text x="550" y="330" text-anchor="middle" fill="white" font-size="14">Seq2Seq</text>
    <text x="550" y="350" text-anchor="middle" fill="white" font-size="12">Models</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="3s" fill="freeze"/>
  </g>
  
  <!-- Era 6: Attention & Transformer (2017) -->
  <g opacity="0">
    <circle cx="650" cy="300" r="12" fill="url(#transformerGrad)" filter="url(#glow)">
      <animate attributeName="r" values="12;18;12" dur="2s" begin="1s" repeatCount="indefinite"/>
    </circle>
    <rect x="610" y="250" width="80" height="30" rx="5" fill="url(#transformerGrad)"/>
    <text x="650" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">2017</text>
    <text x="650" y="330" text-anchor="middle" fill="white" font-size="14">Attention &</text>
    <text x="650" y="350" text-anchor="middle" fill="white" font-size="12">Transformer</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="3.5s" fill="freeze"/>
  </g>
  
  <!-- Era 7: BERT (2018) -->
  <g opacity="0">
    <circle cx="750" cy="300" r="8" fill="url(#transformerGrad)" filter="url(#glow)">
      <animate attributeName="r" values="8;12;8" dur="2s" begin="1.2s" repeatCount="indefinite"/>
    </circle>
    <rect x="720" y="250" width="60" height="30" rx="5" fill="url(#transformerGrad)"/>
    <text x="750" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">2018</text>
    <text x="750" y="330" text-anchor="middle" fill="white" font-size="14">BERT</text>
    <text x="750" y="350" text-anchor="middle" fill="white" font-size="12">Pre-training</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="4s" fill="freeze"/>
  </g>
  
  <!-- Era 8: GPT Series (2018-2023) -->
  <g opacity="0">
    <circle cx="850" cy="300" r="8" fill="url(#transformerGrad)" filter="url(#glow)">
      <animate attributeName="r" values="8;12;8" dur="2s" begin="1.4s" repeatCount="indefinite"/>
    </circle>
    <rect x="820" y="250" width="60" height="30" rx="5" fill="url(#transformerGrad)"/>
    <text x="850" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">2018+</text>
    <text x="850" y="330" text-anchor="middle" fill="white" font-size="14">GPT</text>
    <text x="850" y="350" text-anchor="middle" fill="white" font-size="12">Series</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="4.5s" fill="freeze"/>
  </g>
  
  <!-- Era 9: Large Language Models (2020s) -->
  <g opacity="0">
    <circle cx="950" cy="300" r="12" fill="url(#llmGrad)" filter="url(#glow)">
      <animate attributeName="r" values="12;20;12" dur="2s" begin="1.6s" repeatCount="indefinite"/>
    </circle>
    <rect x="910" y="250" width="80" height="30" rx="5" fill="url(#llmGrad)"/>
    <text x="950" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">2020s</text>
    <text x="950" y="330" text-anchor="middle" fill="white" font-size="14">Large Language</text>
    <text x="950" y="350" text-anchor="middle" fill="white" font-size="12">Models</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="5s" fill="freeze"/>
  </g>
  
  <!-- Era 10: Future -->
  <g opacity="0">
    <circle cx="1050" cy="300" r="8" fill="url(#llmGrad)" filter="url(#glow)">
      <animate attributeName="r" values="8;12;8" dur="2s" begin="1.8s" repeatCount="indefinite"/>
    </circle>
    <rect x="1020" y="250" width="60" height="30" rx="5" fill="url(#llmGrad)"/>
    <text x="1050" y="270" text-anchor="middle" fill="white" font-size="12" font-weight="bold">Future</text>
    <text x="1050" y="330" text-anchor="middle" fill="white" font-size="14">AGI?</text>
    <text x="1050" y="350" text-anchor="middle" fill="white" font-size="12">Beyond</text>
    
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="5.5s" fill="freeze"/>
  </g>
  
  <!-- Progress bar at bottom -->
  <rect x="100" y="500" width="0" height="10" rx="5" fill="url(#llmGrad)" opacity="0.8">
    <animate attributeName="width" from="0" to="950" dur="6s" begin="0s" fill="freeze"/>
  </rect>
  
  <!-- Era labels with animations -->
  <text x="150" y="480" text-anchor="middle" fill="white" font-size="12" opacity="0">
    Early Era
    <animate attributeName="opacity" from="0" to="0.7" dur="0.5s" begin="1s" fill="freeze"/>
  </text>
  
  <text x="350" y="480" text-anchor="middle" fill="white" font-size="12" opacity="0">
    Statistical Era
    <animate attributeName="opacity" from="0" to="0.7" dur="0.5s" begin="2s" fill="freeze"/>
  </text>
  
  <text x="550" y="480" text-anchor="middle" fill="white" font-size="12" opacity="0">
    Neural Era
    <animate attributeName="opacity" from="0" to="0.7" dur="0.5s" begin="3s" fill="freeze"/>
  </text>
  
  <text x="750" y="480" text-anchor="middle" fill="white" font-size="12" opacity="0">
    Transformer Era
    <animate attributeName="opacity" from="0" to="0.7" dur="0.5s" begin="4s" fill="freeze"/>
  </text>
  
  <text x="950" y="480" text-anchor="middle" fill="white" font-size="12" opacity="0">
    LLM Era
    <animate attributeName="opacity" from="0" to="0.7" dur="0.5s" begin="5s" fill="freeze"/>
  </text>
  
  <!-- Animated particles for visual effect -->
  <circle cx="150" cy="300" r="2" fill="white" opacity="0">
    <animate attributeName="cy" from="300" to="200" dur="3s" begin="1s" repeatCount="indefinite"/>
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="1s" fill="freeze"/>
  </circle>
  
  <circle cx="650" cy="300" r="2" fill="white" opacity="0">
    <animate attributeName="cy" from="300" to="180" dur="3s" begin="3.5s" repeatCount="indefinite"/>
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="3.5s" fill="freeze"/>
  </circle>
  
  <circle cx="950" cy="300" r="2" fill="white" opacity="0">
    <animate attributeName="cy" from="300" to="160" dur="3s" begin="5s" repeatCount="indefinite"/>
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="5s" fill="freeze"/>
  </circle>
</svg>`},{title:`嵌套旋转六边形的 Python 模拟`,uuid:`48d4a175-7757-44ea-b459-12eea185da81`,video:`https://z-cdn.chatglm.cn/z-blog/artifact-1.mp4`},{title:`关于麦克斯韦方程组的 Beamer 幻灯片`,uuid:`c85caa2e-adf5-4697-b03d-af59647fe637`,pdf:`https://z-cdn.chatglm.cn/z-blog/maxwell.pdf`}]}),`
`,(0,m.jsx)(n.h3,{children:`幻灯片创建`}),`
`,(0,m.jsx)(n.p,{children:`在 GLM-4.5 工具使用和 HTML 编码能力的基础上，我们开发了一个模型原生的 PPT / Poster 智能体。无论用户需要简单还是复杂的设计，或是上传文档资料， GLM-4.5 Agent 都能自动搜索网络资源、获取相关图片，并生成相应的幻灯片。`}),`
`,(0,m.jsx)(i,{examples:[{title:`塔代伊·波加查尔的成就`,uuid:`e674f111-2f70-4df5-accc-98da4d498058`},{title:`PDF2PPT（ChatGLM 论文）`,uuid:`92e21b4c-b8fd-4909-95b0-e26c814688e7`},{title:`蒙娜丽莎的内心独白`,uuid:`9d6abba7-dd0b-47b6-a552-3aff87b81341`},{title:`海报（大爆炸理论）`,uuid:`666f0626-b285-4722-aa21-98836f4c673a`},{title:`海报（宠物领养）`,uuid:`93defdcb-3902-4492-a72e-775331466eab`}]}),`
`,(0,m.jsx)(n.h3,{children:`全栈开发`}),`
`,(0,m.jsx)(n.p,{children:`GLM-4.5 在前后端开发上游刃有余，是构建现代 Web 应用的利器。为了充分展现这一能力，我们借鉴 Claude Code 框架打造了一款编码智能体。基于预置的全栈网站框架，用户可以一句话生成完整网站，并通过多轮对话轻松添加新功能、完善项目细节。`}),`
`,(0,m.jsx)(a,{examples:[{title:`宝可梦`,uuid:`f8c2f383-51d4-40b8-82e5-63529eaa00db`,url:`https://x0nay6c3g7c1-deploy.space.z.ai`},{title:`中世纪诗歌生成器`,uuid:`2aee0791-1d01-4b59-8f45-1a5bac46f6a1`,url:`https://r0jac6mqda81-deploy.space.z.ai`},{title:`赛博朋克卡牌生成`,uuid:`4b0d2f79-f4fa-4607-aadf-c4514bb594a8 `,url:`https://v01bv6ubed21-deploy.space.z.ai`}]}),`
`,(0,m.jsx)(n.h2,{children:`开始使用 GLM-4.5`}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsxs)(n.strong,{children:[`在 `,(0,m.jsx)(n.a,{href:`https://chat.z.ai`,children:`Z.ai`}),` 上与 GLM-4.5 聊天`]})}),`
`,(0,m.jsxs)(n.p,{children:[`GLM-4.5 可通过 `,(0,m.jsx)(n.a,{href:`https://chat.z.ai`,children:`Z.ai`}),` 平台访问，方法是选择 GLM-4.5 模型选项。该平台全面支持前端产物生成、演示幻灯片创建和全栈开发能力。`]}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsxs)(n.strong,{children:[`在 `,(0,m.jsx)(n.a,{href:`https://docs.bigmodel.cn/cn/guide/models/text/glm-4.5`,children:`BigModel.cn`}),` 上调用 GLM-4.5 API`]})}),`
`,(0,m.jsxs)(n.p,{children:[(0,m.jsx)(n.a,{href:`https://bigmodel.cn/`,children:`BigModel API 平台`}),` 为 GLM-4.5 和 GLM-4.5-Air 模型提供 OpenAI 兼容的接口。有关全面的 API 文档和集成指南，请参考 `,(0,m.jsx)(n.a,{href:`https://docs.bigmodel.cn/cn/guide/models/text/glm-4.5%E3%80%82`,children:`https://docs.bigmodel.cn/cn/guide/models/text/glm-4.5`}),`。`]}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.strong,{children:`将 GLM-4.5 与编码代理一起使用`})}),`
`,(0,m.jsxs)(n.p,{children:[`有关将 GLM-4.5 与 Claude Code 和其他编码代理框架集成的详细说明，请参阅 `,(0,m.jsx)(n.a,{href:`https://docs.bigmodel.cn/cn/guide/develop/claude`,children:`BigModel.cn`}),` 上的文档。`]}),`
`,(0,m.jsx)(n.p,{children:(0,m.jsx)(n.strong,{children:`本地部署 GLM-4.5`})}),`
`,(0,m.jsxs)(n.p,{children:[`GLM-4.5 和 GLM-4.5-Air 的基础和聊天变体的模型权重在 `,(0,m.jsx)(n.a,{href:`https://huggingface.co/collections/zai-org/glm-45-687c621d34bda8c9e4bf503b`,children:`HuggingFace`}),` 和 `,(0,m.jsx)(n.a,{href:`https://modelscope.cn/collections/GLM-45-b8693e2a08984f`,children:`ModelScope`}),` 上公开可用。对于本地部署，GLM-4.5 支持包括 vLLM 和 SGLang 在内的推理框架。全面的部署说明，详见官方 `,(0,m.jsx)(n.a,{href:`https://github.com/zai-org/GLM-4.5`,children:`GitHub 仓库`}),`。`]})]})}function v(e={}){let{wrapper:t}=e.components||{};return t?(0,m.jsx)(t,{...e,children:(0,m.jsx)(_,{...e})}):_(e)}(0,f.createRoot)(document.getElementById(`root`)).render((0,m.jsx)(p.StrictMode,{children:(0,m.jsx)(s,{date:`2025-07-28`,title:{en:`GLM-4.5: Reasoning, Coding, and Agentic Abililties`,zh:`GLM-4.5：原生融合推理、编码和智能体能力`},subtitle:{en:`Our latest frontier model series, excels in reasoning, coding and agentic tasks.`,zh:`我们最新的前沿模型系列，在推理、编码和智能体任务方面表现出色。`},document:{en:`https://docs.z.ai/guides/llm/glm-4.5`,zh:`https://docs.bigmodel.cn/cn/guide/models/text/glm-4.5`},github:`https://github.com/zai-org/GLM-4.5`,huggingface:`https://huggingface.co/collections/zai-org/glm-45-687c621d34bda8c9e4bf503b`,report:`https://arxiv.org/abs/2508.06471`,children:(0,m.jsx)(n,{children:(0,m.jsx)(e,{en:g,zh:v,components:l})})})}));