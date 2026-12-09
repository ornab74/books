#!/usr/bin/env python3
"""Build the paginated NAZA Bitcoin research edition from the editable Markdown.
Requires Python, mistune and weasyprint; fonts are system fonts, not bundled.
"""
from pathlib import Path
import re, html, argparse, json, hashlib
import mistune
from bs4 import BeautifulSoup
from weasyprint import HTML, CSS
ROOT=Path(__file__).resolve().parent
TITLE='NAZA Bitcoin — Beyond the Key'
SUBTITLE='Engineering the post-quantum trust surface'
PIN='a22dc05892696254e11f26cea24a0c50c28eeec7'
md=mistune.create_markdown(escape=True,plugins=['table','strikethrough','url'])

def figure(svg,caption):
    return f'<figure>{svg}<figcaption>{html.escape(caption)}</figcaption></figure>'

def boxes(labels, colors=None, horiz=False, width=620):
    colors=colors or ['#1b6173','#236d78','#71579a','#b27a30','#305e68']
    # Vector-only, legible print diagram.
    h=(len(labels)*67+15) if not horiz else 116
    x0=18; w=width-36; svg=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {h}" role="img">']
    if horiz:
        w=(width-40-(len(labels)-1)*18)/len(labels)
        for i,(title,detail) in enumerate(labels):
            x=20+i*(w+18); col=colors[i%len(colors)]
            svg.append(f'<rect x="{x}" y="21" width="{w}" height="70" rx="7" fill="#f0f5f5" stroke="{col}" stroke-width="2"/>')
            svg.append(f'<text x="{x+w/2}" y="44" text-anchor="middle" font-family="Lato" font-size="15" font-weight="bold" fill="{col}">{html.escape(title)}</text>')
            for j,line in enumerate(detail.split('|')):svg.append(f'<text x="{x+w/2}" y="{63+j*14}" text-anchor="middle" font-family="Lato" font-size="11.5" fill="#283e47">{html.escape(line)}</text>')
            if i<len(labels)-1:svg.append(f'<path d="M {x+w+2} 55 h 12 m -5 -4 l 5 4 -5 4" stroke="#76989d" stroke-width="2" fill="none"/>')
    else:
        for i,(title,detail) in enumerate(labels):
            y=8+i*67; col=colors[i%len(colors)];svg.append(f'<rect x="{x0}" y="{y}" width="{w}" height="50" rx="6" fill="#f2f6f6" stroke="#d0dddd"/>');svg.append(f'<rect x="{x0}" y="{y}" width="8" height="50" rx="3" fill="{col}"/>');svg.append(f'<text x="{x0+20}" y="{y+21}" font-family="Lato" font-size="16" font-weight="bold" fill="{col}">{html.escape(title)}</text>');svg.append(f'<text x="{x0+20}" y="{y+39}" font-family="Lato" font-size="12.3" fill="#344b54">{html.escape(detail)}</text>')
            if i<len(labels)-1:svg.append(f'<path d="M {width/2} {y+50} v 14 m -5 -5 l 5 5 5 -5" fill="none" stroke="#799ba0" stroke-width="2"/>')
    return ''.join(svg)+'</svg>'

def chart_chsh():
    vals=[('Null',0,'#83969a'),('Physical, v=1',2.828427,'#1b7183'),('Oracle, alpha=.5',3.414214,'#76549e'),('Oracle, alpha=1',4,'#9a6b25')];s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 245">'];start=187;scale=96
    for i,(n,v,c) in enumerate(vals):
        y=25+i*43;s.append(f'<text x="8" y="{y+16}" font-family="Lato" font-size="14" fill="#254452">{n}</text><rect x="{start}" y="{y}" width="{max(2,v*scale)}" height="24" rx="3" fill="{c}"/><text x="{start+v*scale+8}" y="{y+17}" font-family="Lato" font-size="12" fill="#233d48">{v:.3f}</text>')
    for v,tag in [(2,'Local bound'),(2.828427,'Quantum bound')]:
        x=start+v*scale;s.append(f'<line x1="{x}" y1="15" x2="{x}" y2="204" stroke="#253d46" stroke-width="1.2" stroke-dasharray="4 4"/><text x="{x}" y="222" text-anchor="middle" font-size="10.5" font-family="Lato" fill="#42585e">{tag}</text>')
    return ''.join(s)+'</svg>'

def fork_diagram():
    s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 188">'];s.append('<path d="M35 91 H275 M275 91 L325 39 H593 M275 91 L325 143 H593" stroke="#69888e" stroke-width="4" fill="none"/>')
    for x,y,t,d,col in [(35,91,'102','shared','#5c767e'),(185,91,'103','F / checkpoint','#245e6c'),(325,39,'104','ordinary','#466c78'),(485,39,'105','ordinary','#466c78'),(325,143,'104','domain C','#7959a1'),(485,143,'105','domain C','#7959a1')]:
        s.append(f'<rect x="{x-21}" y="{y-18}" width="84" height="36" rx="5" fill="{col}"/><text x="{x+21}" y="{y+5}" font-family="Lato" font-size="16" text-anchor="middle" fill="white" font-weight="bold">{t}</text><text x="{x+21}" y="{y+34}" font-family="Lato" font-size="12" text-anchor="middle" fill="#2f4752">{d}</text>')
    s.append('<text x="275" y="19" font-family="Lato" font-size="13" fill="#294c57" font-weight="bold">H = 104</text>');return ''.join(s)+'</svg>'

def timeline():
    s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 204">'];
    for i,(f,m,t,c) in enumerate([(104,110,'Original active chain','#1c7382'),(105,111,'After reconfirmation','#7858a1')]):
        y=58+i*92;s.append(f'<text x="12" y="{y-23}" font-family="Lato" font-size="14" font-weight="bold" fill="{c}">{t}</text>');
        for n in range(104,112):
            x=20+(n-104)*76;fill=c if n==f else ('#d3e7e7' if n>=m else '#eef3f3');s.append(f'<rect x="{x}" y="{y}" width="62" height="30" rx="4" fill="{fill}" stroke="#bfd0d0"/><text x="{x+31}" y="{y+20}" text-anchor="middle" font-family="Lato" font-size="13" fill="'+('white' if n==f else '#2a4651')+f'">{n}</text>');
        x=20+(m-104)*76;s.append(f'<text x="{x+31}" y="{y+45}" text-anchor="middle" font-family="Lato" font-size="10" fill="#1d5666">eligible</text>')
    return ''.join(s)+'</svg>'

figures={
'1. The ledger after the key':figure(boxes([('Consensus','Validate block and script rules independently.'),('Wallet and independent review','Construct and inspect intent; owner authorizes.'),('NAZA advisory layer','Authenticate a bounded statement, not a spend.'),('Booklets and SSH','Protect typed data and administrative transport.'),('Custody and operations','Enroll, rotate, back up, and recover distinct keys.')]),'Figure 1. Independent protection and authority boundaries. The arrows are interfaces, not automatic transfers of power.'),
'10. Authenticated encryption and the chunked booklet':figure(boxes([('Typed job','Palette, operation, scope, payload.'),('Sealing context','Recipient encapsulation, header, salt, record index.'),('Padded records','HKDF-derived AES-GCM key per record.'),('Two signatures','Both sign the same ordered ciphertext transcript.'),('Receiver','Verify all records and policy, then claim receipt.')]),'Figure 2. Palette PQ booklet lifecycle. Producer authentication and replay acceptance are separate from decryption.'),
'17. Key rotation as a recoverable transaction':figure(boxes([('DECIDED','Persist one reason and transaction ID.'),('KEY_STAGED','Durable candidate identity.'),('REMOTE_ADDED','Keep both authorizations during transition.'),('NEW_KEY_VERIFIED','Authenticate a fresh candidate session.'),('ACTIVE_POINTER_COMMITTED','Select the new local identity.'),('OLD_KEY_REMOVED','Retire the prior managed entry.'),('COMPLETE','Verify a fresh connection again.')]),'Figure 3. Durable SSH rotation phases. Before cutover the old pointer remains selected; after cutover recovery continues with the new identity.'),
'20. Nonlocality, decoherence and the proposed oracle':figure(chart_chsh(),'Figure 4. Analytic expectations for selected model parameters, not physical measurements. The oracle exceeds the ordinary quantum bound by its declared axiom.'),
'24. Choosing a chain rather than just a program':figure(fork_diagram(),'Figure 5. The private example keeps the common history and requires the selected checkpoint F and new domain C beginning at H.'),
'30. What a signing interface must show':figure(boxes([('Unsigned PSBT','Exact container bytes; unsigned intent I.'),('Owner signing','New signatures, same transaction intent.'),('Signed PSBT','Container digest changes; intent I remains.'),('Fee mutation','Changed output amount creates intent I2.')]),'Figure 6. Exact container identity and unsigned intent have different lifetimes. I2 requires a fresh acknowledgement.'),
'32. Owner-opt-in recovery: commit the authority before the loss':figure(timeline(),'Figure 7. Actual test maturity arithmetic: funding moved from height 104 to 105, shifting the earliest six-block recovery inclusion from 110 to 111.'),
}

def build_html():
    toc=[]; sections=[]; n=0
    for f in sorted((ROOT/'manuscript').glob('*.md')):
        content=f.read_text(); soup=BeautifulSoup(md(content),'html.parser'); part_id=None; part_name=None; curr=[]; chapters=[]; intro=[]; is_atlas=f.name.startswith('10-')
        for node in list(soup.contents):
            if getattr(node,'name',None)=='h1':
                part_name=node.get_text();part_id='part-'+f.name[:2];node['id']=part_id;continue
            if getattr(node,'name',None)=='h2':
                if curr:chapters.append(curr)
                curr=[node];n+=1;node['id']=f'chapter-{n}';toc.append(('chapter',node['id'],node.get_text()));continue
            if curr:curr.append(node)
            else:intro.append(node)
        if curr:chapters.append(curr)
        # Create part header at the top of the first chapter to avoid empty part opener pages.
        idx=len(toc)-len(chapters);toc.insert(idx,('part',part_id,part_name))
        first=True
        for ch in chapters:
            name=ch[0].get_text(); pieces=[]
            if first:
                pieces.append(f'<div class="part-intro" id="{part_id}"><h1>{html.escape(part_name)}</h1>'+''.join(map(str,intro))+'</div>');first=False
            pieces.append(str(ch[0])); rest=''.join(map(str,ch[1:]));
            # Place diagrams after the first explanatory paragraph when possible.
            if name in figures:
                a=rest.find('</p>');rest=rest[:a+4]+figures[name]+rest[a+4:] if a!=-1 else figures[name]+rest
            pieces.append(rest)
            sections.append('<section class="chapter'+(' atlas' if is_atlas else '')+'">'+''.join(pieces)+'</section>')
        if not chapters: sections.append('<section class="part" id="'+part_id+'"><h1>'+html.escape(part_name)+'</h1>'+''.join(map(str,intro))+'</section>')
    cover_svg='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 190" style="width:100%;margin-top:18pt"><g fill="none" stroke="#5b929c" stroke-width="2"><path d="M28 95L150 32L280 95L410 32L532 95L410 158L280 95L150 158Z"/><path d="M150 32L150 158M410 32L410 158M28 95H532"/></g><g stroke="#122f3a" stroke-width="4"><circle cx="28" cy="95" r="13" fill="#6cd2d5"/><circle cx="150" cy="32" r="16" fill="#d4a35d"/><circle cx="150" cy="158" r="16" fill="#a890ce"/><circle cx="280" cy="95" r="28" fill="#d9eeee"/><circle cx="410" cy="32" r="16" fill="#a890ce"/><circle cx="410" cy="158" r="16" fill="#d4a35d"/><circle cx="532" cy="95" r="13" fill="#6cd2d5"/></g><text x="280" y="101" text-anchor="middle" font-family="Lato" font-size="17" font-weight="bold" fill="#163c48">H/F/C</text></svg>'''
    cover=f'<section class="cover"><p class="kicker">A RESEARCH MONOGRAPH</p><h1>NAZA<br>Bitcoin</h1><p class="sub">Beyond the Key<br>Engineering the post-quantum trust surface</p>{cover_svg}<div class="meta"><b>Research &amp; engineering edition</b><br>History-preserving Bitcoin fork · NAZA · Palette PQ<br>Quantum-inspired simulations · secure OpenSSH<br><br>09 DECEMBER 2026 &nbsp; / &nbsp; ornab74 research collection</div></section>'
    front='''<section class="front notice"><h1>About this edition</h1><p>This technical monograph and engineering companion was prepared from the user's recorded research proposals, the pinned public <b>ornab74/bitcoin</b> native branch, and the original NAZA and Roadscanner component specifications. It is organized into original explanatory chapters, practical laboratory exercises, selected primary-source protocol and verification records, and an annotated source atlas.</p><p><b>Research status:</b> this is a private-regtest prototype, not an independently audited release, a public chain activation, an investment recommendation, or a proof of post-quantum Bitcoin spending. The physical non-locality and decoherence ideas discussed in the recording remain unverified hypotheses. Model outputs and daily randomized signals do not establish key theft or confer spending authority.</p><p><b>Evidence:</b> the manuscript labels historical native results, fresh source checks, simulated records, cryptographic authentication, and future proposals separately. Primary-source excerpts retain their original stage context. The supplied automatic transcript was not manually verified. The book does not republish the raw recording or unverified personal allegations.</p><p><b>Edition anchor:</b> native Bitcoin source commit <code>'''+PIN+'''</code>. See Part XI for the complete source guide. The underlying source is preserved at the referenced public repositories. No secret key material, production wallets, model weights or private operational data are included.</p><p><b>License notice:</b> Bitcoin Core material retains the upstream MIT notice. Referenced NAZA and Roadscanner source retains its original GNU GPL version 3 notices. Portable OpenSSH and other dependencies retain their own licenses. The book's source package includes the applicable upstream notice for reproduced code excerpts.</p><p class="small">Layout: print-oriented 6.5 × 9.5 inch research edition. Bookmarks and linked contents support navigation. No affiliation with the Bitcoin Core, NIST, OpenSSH, or IBM Quantum projects is implied.</p></section>'''
    tochtml=['<section class="toc"><h1>Contents</h1><p class="small">Original analysis · laboratory handbook · primary records · source atlas</p>']
    for kind,id,title in toc:
        cl='toc-part' if kind=='part' else 'toc-entry'; tochtml.append(f'<div class="{cl}"><a href="#{id}">{html.escape(title)}</a></div>')
    tochtml.append('</section>')
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>'+TITLE+'</title><meta name="description" content="Research monograph and annotated engineering reference"><link rel="stylesheet" href="book.css"></head><body>'+cover+front+''.join(tochtml)+''.join(sections)+'</body></html>',toc

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--output',default='NAZA_Bitcoin_Beyond_the_Key.pdf');ap.add_argument('--count-only',action='store_true');args=ap.parse_args()
    doc,toc=build_html(); (ROOT/'book.html').write_text(doc,encoding='utf-8');
    rendered=HTML(string=doc,base_url=str(ROOT)).render(stylesheets=[CSS(filename=str(ROOT/'book.css'))]);
    print('Pages:',len(rendered.pages),flush=True)
    # Store section page map via actual anchors (1-based physical pages).
    anchors={k:i+1 for i,p in enumerate(rendered.pages) for k in p.anchors};page_map=[{'kind':k,'id':i,'title':t,'page':anchors.get(i)} for k,i,t in toc];(ROOT/'references/page-map.json').write_text(json.dumps(page_map,indent=2)+'\n');
    if not args.count_only:rendered.write_pdf(str(ROOT/args.output))
