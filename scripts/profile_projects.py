"""Public repository validation and original Landmarks-style SVG cards."""
from datetime import datetime
from html import escape
from pathlib import Path
import textwrap
from profile_theme import dark_svg, light_svg

PROJECT_NAMES=('push-my-tabs','cookbook','let-him-grill','penguin-patches')
DISPLAY_NAMES={'cookbook':'Cookbook','push-my-tabs':'Push My Tabs','let-him-grill':'Let Him Grill','penguin-patches':'Penguin Patches'}

def validate_project(meta, languages, name):
    if meta.get('full_name')!='pengusto/'+name or meta.get('private') is not False:
        raise ValueError('Expected selected public repository: '+name)
    if meta.get('html_url')!='https://github.com/pengusto/'+name:
        raise ValueError('Unexpected project URL')
    if type(meta.get('stargazers_count')) is not int or meta['stargazers_count']<0:
        raise ValueError('Invalid star count')
    if not isinstance(languages,dict) or any(not isinstance(k,str) or type(v) is not int or v<=0 for k,v in languages.items()):
        raise ValueError('Invalid public language bytes')
    topics=meta.get('topics',[])
    if not isinstance(topics,list) or any(not isinstance(t,str) for t in topics):
        raise ValueError('Invalid project topics')
    datetime.fromisoformat(meta['pushed_at'].replace('Z','+00:00'))
    description=meta.get('description') or ''
    if not isinstance(description,str): raise ValueError('Invalid description')
    return {'name':name,'description':description,'url':meta['html_url'],'topics':topics[:3],
            'stars':meta['stargazers_count'],'pushed_at':meta['pushed_at'],
            'languages':dict(sorted(languages.items(),key=lambda kv:(-kv[1],kv[0])))}

FONT="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

def text(x,y,value,size=16,color='#c8c0d5',weight=400,mono=False,anchor='start'):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="{MONO if mono else FONT}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>'

def wrap_svg(width,height,label,body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label)}"><title>{escape(label)}</title>{body}</svg>'

# Hand-written summaries keep every card complete at this size.
SUMMARIES={
    'push-my-tabs':('Keyboard shortcuts and quick actions','to move and switch browser tabs.'),
    'cookbook':('Focused agent workflows for Codex','and Claude Code.'),
    'let-him-grill':('A planning skill that settles the easy','choices and stops at the hard ones.'),
    'penguin-patches':('13 Android patches, including Infinity','for Reddit with your own API client.'),
}
ICONS={
    'push-my-tabs':'<path d="M3 9h8V4h8l2 5h8v17H3z"/>',
    'cookbook':'<path d="M6 4h17a3 3 0 0 1 3 3v21H9a3 3 0 0 1-3-3zM6 25a3 3 0 0 1 3-3h17M11 10h10M11 15h10"/>',
    'let-him-grill':'<path d="M16 3c2 7 10 9 10 17a10 10 0 0 1-20 0c0-4 2-7 5-9 0 3 1 5 3 5 2-4 0-8 2-13z"/>',
    'penguin-patches':'<path d="M5 5h9v4a3 3 0 1 0 4 0V5h9v9h-4a3 3 0 1 0 0 4h4v9H5V18h4a3 3 0 1 0 0-4H5z"/>',
}
THEMES={
    '':('#141120','#4b3a6b','#f5efff','#cbbfe0','#8f83a8',{'push-my-tabs':'#8ab4ff','cookbook':'#ffb86b','let-him-grill':'#ff8a8a','penguin-patches':'#b79cf7'}),
    '-light':('#f7f8ff','#ddd0ee','#30203f','#554568','#776a89',{'push-my-tabs':'#2f62c9','cookbook':'#a85d0c','let-him-grill':'#c13d3d','penguin-patches':'#6b3fb0'}),
}
PROJECT_FILES=tuple('assets/project-'+name+suffix+'.svg' for name in PROJECT_NAMES for suffix in ('','-light'))

def render_projects(assets, projects):
    if [p['name'] for p in projects]!=list(PROJECT_NAMES):
        raise ValueError('Selected public project order changed')
    for p in projects:
        name=p['name']
        languages=list(p['languages'])
        pushed=datetime.fromisoformat(p['pushed_at'].replace('Z','+00:00')).strftime('%b %Y')
        for suffix,(background,edge,title,body,muted,accents) in THEMES.items():
            accent=accents[name]
            svg=f'<rect x="1" y="1" width="418" height="178" rx="16" fill="{background}" stroke="{edge}"/>'
            svg+=f'<rect x="20" y="20" width="48" height="48" rx="12" fill="{accent}" fill-opacity=".14"/>'
            svg+=f'<g transform="translate(28 28)" fill="none" stroke="{accent}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round">{ICONS[name]}</g>'
            svg+=text(82,52,DISPLAY_NAMES[name],23,title,700)
            svg+=text(398,32,'\u2197',18,accent,anchor='end')
            for row,line in enumerate(SUMMARIES[name]):
                svg+=text(22,100+row*23,line,16,body)
            svg+=f'<circle cx="28" cy="153" r="5" fill="{accent}"/>'
            svg+=text(40,158,languages[0] if languages else 'Code',13,muted)
            stars=f"\u2605 {p['stars']} \u00b7 " if p['stars'] else ''
            svg+=text(398,158,stars+'updated '+pushed,13,muted,anchor='end')
            label=DISPLAY_NAMES[name]+': '+' '.join(SUMMARIES[name])
            (assets/('project-'+name+suffix+'.svg')).write_text(wrap_svg(420,180,label,svg))
