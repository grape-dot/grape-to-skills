"""Build an editable deck from a UTF-8 JSON plan. Python 3.9+, lxml."""
import sys,json,posixpath as pp,re,hashlib
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as E
root=Path(__file__).resolve().parents[1]
books={k:ZipFile(root/'assets'/f'{v}.pptx') for k,v in [('H','Heritage'),('L','Layouts')]}
R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
P='{http://schemas.openxmlformats.org/presentationml/2006/main}'
A='{http://schemas.openxmlformats.org/drawingml/2006/main}'
def xml(z,k):return E.fromstring(z.read(k))
def raw(a):return E.tostring(a,encoding='UTF-8',xml_declaration=True)
def shapes(a):
    for s in a.find('.//'+P+'spTree')[2:]:
        info=s.find('.//'+P+'cNvPr')
        yield info.get('id'),s,''.join(t.text or '' for t in s.iter(A+'t'))
def catalog():
    for k,z in books.items():
        for i in range(1,21 if k=='H' else 17):
            a=xml(z,f'ppt/slides/slide{i}.xml')
            print(f'\n## {k}{i:02}')
            for id,s,t in shapes(a):
                if t:print(f'- {id} {t}')
                elif s.tag==P+'pic' and id!='9900':print(f'- {id} [图片]')
                elif s.tag==P+'graphicFrame':print(f'- {id} [原生图表]')
def build(plan,out):
    pages=json.loads(plan.read_text(encoding='utf-8-sig'))
    if not isinstance(pages,list) or not pages:raise ValueError('Expected nonempty list')
    base=books['H']
    pr='ppt/presentation.xml';rr='ppt/_rels/presentation.xml.rels';ct='[Content_Types].xml'
    pres,rels,types=[xml(base,k) for k in (pr,rr,ct)]
    ids=pres.find(P+'sldIdLst');ids.clear()
    for r in list(rels):
        if r.get('Type').endswith('/slide'):rels.remove(r)
    def discard(k):return k.startswith(('ppt/slides/','ppt/media/','ppt/notesSlides/'))
    data={k:base.read(k) for k in base.namelist() if not discard(k)}
    for r in list(types):
        if discard(r.get('PartName','').lstrip('/')):types.remove(r)
    def put(path,content,mime):
        if path in data:return
        data[path]=content
        E.SubElement(types,types.tag.rsplit('}',1)[0]+'}Override',PartName='/'+path,ContentType=mime)
    for ix,page in enumerate(pages,1):
        code=page['layout']
        if not re.fullmatch('[HL][0-9]{2}',code):raise ValueError(code)
        z=books[code[0]];n=int(code[1:])
        a=xml(z,f'ppt/slides/slide{n}.xml')
        links=xml(z,f'ppt/slides/_rels/slide{n}.xml.rels')
        changes=page.get('text',{}).copy();pics=page.get('images',{}).copy();replace={}
        for id,s,t in shapes(a):
            if t and (id in changes or (id=='3' and t==f'{n:02}')):
                v=str(changes.pop(id,f'{ix:02}'))
                runs=list(s.iter(A+'t'));runs[0].text=v
                for u in runs[1:]:u.text=''
                s.find('.//'+P+'cNvPr').set('name',v or '文本')
            if id in pics and s.tag==P+'pic':
                path=plan.parent/pics.pop(id)
                buf=path.read_bytes()
                if not buf.startswith((b'\x89PNG',b'\xff\xd8')):raise ValueError(path)
                blip=s.find('.//'+A+'blip');rid='img'+id
                blip.set('{'+R+'}embed',rid);replace[rid]=buf
                E.SubElement(links,links[0].tag,Id=rid,Type=R+'/image',Target='new')
        if changes or pics:raise ValueError((ix,code,changes,pics))
        for r in list(links):
            kind=r.get('Type').split('/')[-1];rid=r.get('Id')
            src=pp.normpath(pp.join('ppt/slides',r.get('Target'))).lstrip('/')
            if kind=='notesSlide':links.remove(r)
            elif kind=='image':
                if not a.xpath('//*[@r:embed=$id]',namespaces={'r':R},id=rid):links.remove(r);continue
                buf=replace[rid] if rid in replace else z.read(src)
                ext='png' if buf.startswith(b'\x89PNG') else 'jpeg'
                dest='ppt/media/'+hashlib.sha256(buf).hexdigest()[:24]+'.'+ext
                put(dest,buf,'image/'+ext);r.set('Target','/'+dest)
            elif kind=='chart':
                dest=f'ppt/charts/chart{ix}.xml'
                put(dest,z.read(src),'application/vnd.openxmlformats-officedocument.drawingml.chart+xml')
                r.set('Target','/'+dest)
                sub=xml(z,pp.join(pp.dirname(src),'_rels',pp.basename(src)+'.rels'))
                for item in sub:
                    book=pp.normpath(pp.join(pp.dirname(src),item.get('Target'))).lstrip('/')
                    target=f'ppt/embeddings/data{ix}.xlsx'
                    put(target,z.read(book),'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
                    item.set('Target','/'+target)
                data[f'ppt/charts/_rels/chart{ix}.xml.rels']=raw(sub)
        name=f'ppt/slides/slide{ix}.xml'
        put(name,raw(a),'application/vnd.openxmlformats-officedocument.presentationml.slide+xml')
        data[f'ppt/slides/_rels/slide{ix}.xml.rels']=raw(links)
        E.SubElement(rels,rels[0].tag,Id=f's{ix}',Type=R+'/slide',Target='/'+name)
        E.SubElement(ids,P+'sldId',id=str(ix+255),attrib={'{'+R+'}id':f's{ix}'})
    data.update({pr:raw(pres),rr:raw(rels),ct:raw(types)})
    for k,v in data.items():
        if k.endswith('.rels'):
            for r in E.fromstring(v):
                if r.get('TargetMode')=='External':continue
                path=pp.normpath(pp.join(pp.dirname(pp.dirname(k)),r.get('Target'))).lstrip('/')
                if path not in data:raise ValueError((k,path))
    with ZipFile(out,'x',ZIP_DEFLATED) as z:
        for k,v in data.items():z.writestr(k,v)
if __name__=='__main__':
    if sys.argv[1:]==['--list']:catalog()
    elif len(sys.argv)==3:build(Path(sys.argv[1]),Path(sys.argv[2]))
    else:sys.exit('build.py --list | build.py plan.json output.pptx')

