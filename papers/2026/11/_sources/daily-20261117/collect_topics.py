"""Capture exact topical leads, never turn all recent titles into a queue."""
import runpy, concurrent.futures
import sys
from pathlib import Path

IDS = '''17338 17339 17340 17388 17394 17395 17398 17440 17460 17461 17472 17481 17484 17495 17501 17515 17520 17524 17526 17527 17529 17563 17585 17598 17605 17610 17620 17621 17626 17629 17632 17639 17658 17662 17671 17681 17696 17728 17737 17751 17753 17754 17763 17766 17767 17772 17775 17784 17786 17788 17790 17796 17797 17806 17808 17814 17820 17824 17827 17831 17834 17846 17850 17853 17856 17857 17864 17867 17868 17876 17879 17880 17883 17900 17908 17910 17924 17930 17933 17939 17953 17955 17958 17967 17991 18026 18030 18035 18053 18067 18075 18088 18089 18096 18099 18101 18104 18113 18114 18124 18127 18145 18163 18176 18261 18272 18274 18284 18293 18330 18367 18372 18392 18397 18417 18419 18422 18453 18459 18471 18482 18485 18494 18514 18516 18523 18527 18531 18533 18542 18549 18550 18553 18562'''.split()

if __name__ == '__main__':
    module=runpy.run_path(str(Path(__file__).parent/'fetch_sources.py'))
    old=runpy.run_path(str(Path(__file__).parent.parent/'daily-20261116/fetch_sources.py'))
    fetch=old['fetch'];fetch.__globals__['ROOT']=Path(__file__).parent
    urls={f'abs_{id}':f'https://arxiv.org/abs/2611.{id}' for id in IDS}
    urls.update({
      'qwen_group':'https://www.alibabagroup.com/en-US/document-2060139246777270272',
      'openaiscience':'https://openai.com/index/broadening-access-to-ai-for-scientists/',
      'kimi_releases':'https://api.github.com/repos/MoonshotAI/kimi-cli/releases?per_page=100&page=1',
    })
    if len(sys.argv)>1 and sys.argv[1]=='evidence':
        approved='17338 17472 17501 17339 17340 17388 17394 17395 17398 17460 17481 17495 17515 17520 17524 17526 17527 17529 17563 17585'.split()
        urls={f'html_{id}':f'https://arxiv.org/html/2611.{id}v1' for id in approved}
    elif len(sys.argv)>1 and sys.argv[1]=='tail':
        from urllib.parse import urlencode
        urls={
          'kimicode_releases':'https://api.github.com/repos/MoonshotAI/kimi-code/releases?per_page=100&page=1',
          'gdm_neon':'https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/',
          'gdm_genie':'https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/',
          'openaiscience_actual':'https://openai.com/index/expanding-chatgpt-for-academic-researchers/',
        }
        query='(cat:cs.CL OR cat:cs.LG OR cat:cs.DC OR cat:cs.AI OR cat:cs.CV OR cat:cs.RO OR cat:cs.AR OR cat:cs.PL OR cat:cs.OS OR cat:cs.PF OR cat:cs.IR OR cat:cs.MA) AND (all:"language model" OR all:transformer OR all:MoE OR all:"world model" OR all:"vision language" OR all:agent OR all:GPU OR all:"diffusion model" OR all:compiler OR all:"reinforcement learning") AND submittedDate:[202611121900 TO 202611131900]'
        urls['arxiv_topic']='https://export.arxiv.org/api/query?'+urlencode({'search_query':query,'start':0,'max_results':1000,'sortBy':'submittedDate','sortOrder':'ascending'})
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        for name, meta in pool.map(fetch,urls.items()):print(name,meta['status'],meta['bytes'],flush=True)
