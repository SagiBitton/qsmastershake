# Puts the texts of marketing/store/texts.json into App Store Connect (official API, key from the Codemagic integration).
# What it does depends on the state of the newest version, and it is safe to run again:
#   waiting for review -> only the English search words and promo line (Apple locks languages; the review is never cancelled)
#   an editable version -> every language: name, subtitle, description, search words, promo, what's new
#   everything live     -> creates version NEXT_VERSION (automatic release) and then fills every language
# With --submit it only attaches the newest finished build of NEXT_VERSION and sends that version to review.
import os,sys,json,time,urllib.request,urllib.error
import jwt
APP='6828295199';NEXT=os.environ.get('NEXT_VERSION','1.2.2');DRY='--dry' in sys.argv
E=os.environ
def key(k): # Codemagic may give the key itself, a pointer to a file, or the key without real line breaks
    k=k.strip().strip('"')
    if k.startswith('@env:'):return key(E[k[5:]])
    if k.startswith('@file:'):return key(open(os.path.expanduser(k[6:])).read())
    if len(k)<200 and os.path.exists(os.path.expanduser(k)):return key(open(os.path.expanduser(k)).read())
    b=k.replace('\\n','\n').replace('-----BEGIN PRIVATE KEY-----','').replace('-----END PRIVATE KEY-----','')
    b=''.join(b.split());return '-----BEGIN PRIVATE KEY-----\n'+'\n'.join(b[i:i+64] for i in range(0,len(b),64))+'\n-----END PRIVATE KEY-----\n'
KEY=key(E['APP_STORE_CONNECT_PRIVATE_KEY'])
def token():
    n=int(time.time());return jwt.encode({'iss':E['APP_STORE_CONNECT_ISSUER_ID'],'iat':n,'exp':n+900,'aud':'appstoreconnect-v1'},KEY,'ES256',{'kid':E['APP_STORE_CONNECT_KEY_IDENTIFIER']})
SITE='https://qsmastershake.com'
class Err(Exception):pass
def api(m,p,b=None):
    if m!='GET' and DRY:print('  dry',m,p);return {}
    r=urllib.request.Request('https://api.appstoreconnect.apple.com/v1/'+p,method=m,data=json.dumps(b).encode() if b else None,headers={'Authorization':'Bearer '+token(),'Content-Type':'application/json'})
    try:
        with urllib.request.urlopen(r,timeout=60) as f:t=f.read();return json.loads(t) if t else {}
    except urllib.error.HTTPError as e:
        t=e.read().decode()
        try:t=' | '.join(x.get('detail','')+' '+str(x.get('source','')) for x in json.loads(t)['errors'])
        except Exception:pass
        raise Err(f'{e.code} {t[:500]}')
T=json.load(open(os.path.join(os.path.dirname(__file__),'../marketing/store/texts.json')));bad=[]
NOW='master,smoothie,juice,fruit,cooking,restaurant,cafe,drink,blender,beach,travel,chef,family,memory' # until the subtitle (with Master + Smoothie) is live
def save(kind,cur,parent,loc,at):
    at={k:v for k,v in at.items() if v}
    rel={'appStoreVersionLocalizations':'appStoreVersion','appInfoLocalizations':'appInfo'}[kind]
    if loc in cur:return api('PATCH',f'{kind}/{cur[loc]["id"]}',{'data':{'type':kind,'id':cur[loc]['id'],'attributes':at}})
    return api('POST',kind,{'data':{'type':kind,'attributes':dict(at,locale=loc),'relationships':{rel:{'data':{'type':rel+'s','id':parent}}}}})
def locs(kind,parent):
    p={'appStoreVersionLocalizations':'appStoreVersions','appInfoLocalizations':'appInfos'}[kind]
    return {x['attributes']['locale']:x for x in api('GET',f'{p}/{parent}/{kind}?limit=50')['data']}
def attempt(what,f):
    try:f();print('  ok ',what);return True
    except Err as e:print('  FAILED',what,e);bad.append(what);return False
if '--submit' in sys.argv:
    v=api('GET',f'apps/{APP}/appStoreVersions?filter[platform]=IOS&filter[versionString]={NEXT}')['data'][0];at=v['attributes'];print(NEXT,at.get('appVersionState'),at['releaseType'])
    assert at.get('appVersionState') in('PREPARE_FOR_SUBMISSION','DEVELOPER_REJECTED'),'nothing to submit'
    for k in range(40):
        b=api('GET',f'builds?filter[app]={APP}&filter[preReleaseVersion.version]={NEXT}&sort=-uploadedDate&limit=1')['data']
        print('build',[(x['attributes']['version'],x['attributes']['processingState'],x['attributes'].get('usesNonExemptEncryption')) for x in b],flush=True)
        if b and b[0]['attributes']['processingState']=='VALID':break
        time.sleep(30)
    else:sys.exit('no finished build yet')
    api('PATCH',f'appStoreVersions/{v["id"]}',{'data':{'type':'appStoreVersions','id':v['id'],'attributes':{'releaseType':'AFTER_APPROVAL'},'relationships':{'build':{'data':{'type':'builds','id':b[0]['id']}}}}});print('build attached')
    L=locs('appStoreVersionLocalizations',v['id']);miss=[c for c,x in L.items() if not all(x['attributes'].get(k) for k in('description','keywords','whatsNew','supportUrl'))];print(len(L),'languages, missing texts:',miss);assert not miss
    open_=api('GET',f'reviewSubmissions?filter[app]={APP}&filter[platform]=IOS&filter[state]=READY_FOR_REVIEW')['data']
    r=open_[0] if open_ else api('POST','reviewSubmissions',{'data':{'type':'reviewSubmissions','attributes':{'platform':'IOS'},'relationships':{'app':{'data':{'type':'apps','id':APP}}}}})['data']
    have=api('GET',f'reviewSubmissions/{r["id"]}/items')['data'];print('items already in the submission:',len(have))
    if not have:api('POST','reviewSubmissionItems',{'data':{'type':'reviewSubmissionItems','relationships':{'reviewSubmission':{'data':{'type':'reviewSubmissions','id':r['id']}},'appStoreVersion':{'data':{'type':'appStoreVersions','id':v['id']}}}}})
    z=api('PATCH',f'reviewSubmissions/{r["id"]}',{'data':{'type':'reviewSubmissions','id':r['id'],'attributes':{'submitted':True}}});print('SUBMITTED',z['data']['attributes']['state'])
    time.sleep(5);print(NEXT,api('GET',f'appStoreVersions/{v["id"]}')['data']['attributes'].get('appVersionState'));sys.exit()
V=api('GET',f'apps/{APP}/appStoreVersions?filter[platform]=IOS&limit=5')['data']
for v in V:print(v['attributes']['versionString'],v['attributes'].get('appVersionState'),v['attributes']['releaseType'])
v=V[0];st=v['attributes'].get('appVersionState') or v['attributes']['appStoreState']
EDIT=('PREPARE_FOR_SUBMISSION','DEVELOPER_REJECTED','REJECTED','METADATA_REJECTED','INVALID_BINARY')
if st in('READY_FOR_DISTRIBUTION','READY_FOR_SALE'):
    print('creating version',NEXT)
    v=api('POST','appStoreVersions',{'data':{'type':'appStoreVersions','attributes':{'platform':'IOS','versionString':NEXT,'releaseType':'AFTER_APPROVAL'},'relationships':{'app':{'data':{'type':'apps','id':APP}}}}}).get('data') or v;st='PREPARE_FOR_SUBMISSION'
vl=locs('appStoreVersionLocalizations',v['id']);en=vl['en-US']['attributes']
print('English now:',json.dumps({k:en.get(k) for k in('keywords','promotionalText','supportUrl','marketingUrl')}))
if st not in EDIT:
    attempt_ids=[i for i in api('GET',f'apps/{APP}/appInfos')['data']]
    print('app info states:',[i['attributes'].get('state') for i in attempt_ids])
    print('version is',st,'-> only the English search words and promo line')
    attempt('en-US promo',lambda:save('appStoreVersionLocalizations',vl,v['id'],'en-US',{'promotionalText':T['en-US']['p']}))
    attempt('en-US keywords',lambda:save('appStoreVersionLocalizations',vl,v['id'],'en-US',{'keywords':NOW}))
else:
    I=[i for i in api('GET',f'apps/{APP}/appInfos')['data'] if (i['attributes'].get('state') or i['attributes'].get('appStoreState')) in EDIT][0]
    pp=locs('appInfoLocalizations',I['id'])['en-US']['attributes'];print('English name/subtitle now:',pp.get('name'),'/',pp.get('subtitle'))
    for c,t in T.items():
        print(c);il=locs('appInfoLocalizations',I['id']);a={'name':t['n'],'subtitle':t['s'],'privacyPolicyUrl':SITE+'/privacy.html'}
        if not attempt('name + subtitle',lambda:save('appInfoLocalizations',il,I['id'],c,a)): # a taken name: keep the plain brand name
            attempt('plain name',lambda:save('appInfoLocalizations',locs('appInfoLocalizations',I['id']),I['id'],c,dict(a,name=T['en-US']['n'])))
        cur=locs('appStoreVersionLocalizations',v['id'])
        attempt('texts',lambda:save('appStoreVersionLocalizations',cur,v['id'],c,{'description':t['d'] or en['description'],'keywords':t['k'],'promotionalText':t['p'],'whatsNew':t['w'] or en.get('whatsNew') or 'More languages in the store, and small fixes.','supportUrl':SITE+'/support.html','marketingUrl':SITE}))
for c,x in sorted(locs('appStoreVersionLocalizations',v['id']).items()):print(c,len(x['attributes'].get('description') or ''),x['attributes'].get('keywords'))
print('DONE, problems:',bad or 'none')
