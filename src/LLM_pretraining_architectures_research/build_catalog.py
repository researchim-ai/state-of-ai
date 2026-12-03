#!/usr/bin/env python3
"""Build the offline browser of papers, datasets, and tools from the two manifests.

Requires markdown-it-py. Run from any directory; --check verifies the committed HTML.
This script does not change Markdown or access the network.
"""
import argparse
import json
import re
from pathlib import Path
from markdown_it import MarkdownIt

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent.parent
TOPICS = dict(scaling='Масштаб и законы обучения', data='Данные и смеси',
              tokenization='Токенизация и байты', attention='Attention и контекст',
              moe='Mixture-of-Experts', alternatives='Блоки и альтернативы',
              training='Распределённое обучение', reports='Отчёты и обзоры')

def date_key(paper):
    """Unknown day/month sort after dated records within the same period."""
    return '-'.join((paper['first_published'].split('-') + ['00', '00'])[:3])

def build():
    papers = json.loads((BASE / 'sources.json').read_text())
    resources = json.loads((BASE / 'resources.json').read_text())
    markdown = (ROOT / 'LLM_pretraining_architectures_research.md').read_text()
    pattern = r'<a name="((?:t|pd|u)\d+)"></a>\s*\n<details>\s*<summary>.*?</summary>(.*?)</details>'
    matches = re.findall(pattern, markdown, re.S)
    cards = dict(matches)
    assert len(cards) == len(matches) == len(papers) + len(resources), 'Card count mismatch'
    renderer = MarkdownIt('commonmark', {'html': False}).enable('table')
    for paper in papers:
        ident = paper['paper_id'].lower()
        body = cards[ident].strip()
        assert f"**[{paper['title']}]({paper['source']})**" in body, ident
        paper['html'] = renderer.render(body)
        paper['search'] = ' '.join([paper['paper_id'], paper['title'], paper['short_title'],
                                    paper['authors'], body, TOPICS[paper['topic']]])
        paper['date_key'] = date_key(paper)
        paper['topic_label'] = TOPICS[paper['topic']]
    for resource in resources:
        ident = resource['resource_id'].lower()
        body = cards[ident].strip()
        assert resource['source'] in body, ident
        dataset = resource['kind'] == 'dataset'
        papers.append(dict(paper_id=resource['resource_id'], title=resource['name'],
                           short_title=resource['name'], authors='', year=None,
                           first_published='Без даты в реестре', date_key='',
                           topic='datasets' if dataset else 'tools',
                           topic_label='Корпуса' if dataset else 'Инструменты и практика',
                           kind=resource['kind'], review_scope='Официальная страница',
                           html=renderer.render(body), source=resource['source'],
                           search=' '.join([resource['resource_id'], resource['name'], body,
                                            resource['category']])))
    data = json.dumps(papers, ensure_ascii=False).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
    template = (BASE / 'catalog-template.html').read_text()
    counts = dict(TOTAL=len(papers), PAPERCOUNT=len(papers)-len(resources),
                  DATACOUNT=sum(r['kind'] == 'dataset' for r in resources),
                  TOOLCOUNT=sum(r['kind'] != 'dataset' for r in resources))
    result = template.replace('__PAPERS_JSON__', data)
    for key, value in counts.items():
        result = result.replace(f'__{key}__', str(value))
    return result

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    output = ROOT / 'LLM_pretraining_catalog.html'
    result = build()
    if args.check:
        if not output.exists() or output.read_text() != result:
            parser.exit(1, 'Catalog is stale. Run build_catalog.py.\n')
        print('Catalog matches the manifest and Markdown cards.')
    else:
        output.write_text(result)
        print(output)
