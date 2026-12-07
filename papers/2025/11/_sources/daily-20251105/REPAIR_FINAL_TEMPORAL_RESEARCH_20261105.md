<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Research by Joey David.">
  <title>Research | Joey David</title>
  <link rel="preload" href="/media/fonts/Newsreader-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/media/fonts/JetBrainsMono-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="icon" type="image/svg+xml" href="/media/logo.svg">
  <link rel="icon" type="image/png" href="/media/logo.png">
  <script>
    const getDeviceTheme = () => {
      try {
        if (window.matchMedia("(prefers-color-scheme: dark)").matches) return "dark";
        if (window.matchMedia("(prefers-color-scheme: light)").matches) return "light";
      } catch {
        return "dark";
      }
      return "dark";
    };
    document.documentElement.setAttribute("data-theme", getDeviceTheme());
  </script>
  <link rel="stylesheet" href="/style.css">
</head>
<body>
  <a class="skip-link" href="#main-content">Skip to content</a>
  <div id="loading-indicator"></div>
  <div class="page">
    <header class="site-header" data-search-ignore>
      <div class="header-row">
        <div class="header-identity">
          <img class="profile-avatar" src="/media/kayak_cropped.webp" alt="Joey David profile" decoding="async" width="400" height="373" fetchpriority="high">
          <div class="name-block">
          <a href="/" class="name-link"><h1>Joey David</h1></a>
          </div>
        </div>
        <div class="header-actions">
          <button id="search-trigger" class="search-button" type="button" aria-label="Search"><span>Search</span><kbd><span class="search-cmd">⌘</span><span class="search-plus">+</span><span class="search-key">K</span></kbd></button>
          <button id="theme-toggle" class="theme-toggle" type="button" aria-label="Toggle theme"><span class="theme-icon"></span></button>
        </div>
      </div>
      <nav class="main-nav" aria-label="Primary navigation">
        <a href="/">home</a>
        <a href="/research/" aria-current="page">research</a>
        <a href="/projects/">projects</a>
        <a href="/about/">about</a>
        <a href="/misc/">misc</a>
      </nav>
    </header>

    <main id="main-content">
      <section class="animate-fade-up stagger-2">
        <div class="publication-list">
        <div class="section-link is-first-section"><h2>Recent Research</h2><span>↗</span></div>
          <div class="year-group">
            <p class="year-label">2026</p>
            <article class="publication" id="behavioral-rate-fine-tuning" data-search="The Behavioral Rate of Fine-Tuning Compression as a Measure of Useful Information Joey David Paul Caillon Alexandre Allauzen compression LoRA fine-tuning">
              <h2>The Behavioral Rate of Fine-Tuning: Compression as a Measure of Useful Information</h2>
              <p class="publication-meta">Joey David, Paul Caillon, Alexandre Allauzen · Under review</p>
              <div class="publication-links">
                <a href="https://arxiv.org/abs/2611.06598">arXiv ↗</a>
                <a href="https://github.com/joey-david/fineqcomp">GitHub ↗</a>
              </div>
            </article>

            <article class="publication" id="masters-thesis" data-search="Information Constraints in Fine-tuning and Reasoning Language Models master's thesis Joey David IASD PSL MILES LAMSADE Paul Caillon Alexandre Allauzen LoRA compression rate-distortion reasoning trajectories chain-of-thought state">
              <h2>Master's thesis · Information Constraints in Fine-tuning and Reasoning Language Models</h2>
              <p class="publication-meta">Joey David · M2 IASD, PSL · Highest honours band · Supervised by Paul Caillon and Alexandre Allauzen</p>
              <p class="publication-summary">How much information must a model acquire or keep for a learned behavior to survive fine-tuning or multi-step reasoning? The fine-tuning half was later developed into <a href="#behavioral-rate-fine-tuning">The Behavioral Rate of Fine-Tuning</a>, now on arXiv.</p>
              <div class="publication-links">
                <a href="/media/research/joey_david_masters_thesis_2026.pdf">PDF ↗</a>
              </div>
            </article>

            <article class="publication" id="counterfactual-goal-binding" data-search="Counterfactual Goal Binding for Scheming Detection Latent Intent Joey David AI safety mechanistic interpretability hidden objectives hidden states scheming deception monitoring">
              <h2>Counterfactual Goal Binding for Scheming Detection</h2>
              <p class="publication-meta">Joey David · Ongoing AI safety research</p>
              <div class="publication-links">
                <a href="https://github.com/joey-david/latent-intent">GitHub ↗</a>
              </div>
            </article>
          </div>

          <div class="year-group">
            <p class="year-label">2025</p>
            <article class="publication" id="temporal-predictors" data-search="Temporal Predictors of Outcome in Reasoning Language Models Joey David arXiv cs.CL hidden states correctness reasoning tokens">
              <h2>Temporal Predictors of Outcome in Reasoning Language Models</h2>
              <p class="publication-meta">Joey David · arXiv, cs.CL</p>
              <div class="publication-links">
                <a href="https://arxiv.org/abs/2511.14773">arXiv ↗</a>
                <a href="https://github.com/joey-david/latent-correctness-probe">GitHub ↗</a>
              </div>
            </article>

            <article class="publication" id="uveitis-localization" data-search="Transformer-based localization of uveitis symptoms Joey David medical imaging semi-supervised ViT INSA DISP">
              <h2>Transformer-based localization of uveitis symptoms</h2>
              <p class="publication-meta">Joey David, Robin Jacquot, Tao Wang · INSA Lyon, DISP Laboratory</p>
              <div class="publication-links">
              </div>
            </article>
          </div>
        </div>
      </section>
    </main>

    <footer class="site-footer" data-search-ignore>
      <p>© 2026</p>
      <div>
        <a href="https://x.com/t0rt0ised">X</a>
        <a href="https://github.com/joey-david">GitHub</a>
        <a href="https://scholar.google.com/citations?hl=en&amp;user=J3oOQioAAAAJ">Scholar</a>
        <a href="/media/joey_david_resume_2026.pdf">Resume</a>
        <a href="/upload/">Share</a>
      </div>
    </footer>
  </div>
  <dialog id="search-dialog" class="search-dialog">
    <div class="search-backdrop" data-close></div>
    <div class="search-modal">
      <div class="search-input-wrapper">
        <span class="search-icon" aria-hidden="true">⌕</span>
        <input id="search-input" type="text" placeholder="Search" autocomplete="off" spellcheck="false">
      </div>
      <div id="search-results" class="search-results">
        <div class="search-empty">Pages, research, projects</div>
      </div>
    </div>
  </dialog>
  <script src="/js/main.js" defer></script>
</body>
</html>
