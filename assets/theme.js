(function(){
  'use strict';
  if(window.partnerRoute) return;
  const site=location.hostname.replace(/^www\./,'').split('.')[0];
  if(!['trustify.co','my4d.co','www.my4d.co','www.trustify.co'].includes(location.hostname))return;
  const routes=site==='trustify'?{'ttbet.co/RFA51359516':'A51359516'}:{
    '12boss.net/RFA60227383':'A60227383','bcb88j.com/RFAA8723385':'AA8723385',
    'laicibet.net/RFA5635588A':'A5635588A','2bvbx.com/RFMY4D.BVBX':'MY4D.BVBX',
    'v12luck.com/RFMY4D.V12':'MY4D.V12','3x44my.com/RFMY4D.X44':'MY4D.X44'
  };
  const clean=()=>location.pathname.replace(/\/(index\.html)?$/,'').replace(/^\//,'')||'home';
  const allowed=p=>/^(home|bk8|surewin|review\/ttbet|ms|bet|payout|play-guide|casino-reviews|dictionary\.html|4d-prize-guide|prize-history|past-results|(?:magnum-4d|sports-toto-4d|da-ma-cai|east-malaysia-4d|west-malaysia-4d|sabah-88-4d|sandakan-stc-4d|special-cash-sweep)-results)$/.test(p)?p:'other';
  const page=()=>allowed(clean());
  let ref='';
  try{ref=new URL(document.referrer).hostname}catch{}
  const q=new URLSearchParams(location.search);
  const paid=['gclid','gbraid','wbraid','dclid','msclkid','gad_source'].some(k=>q.has(k))||/paid|cpc|ppc|display|cpm/i.test(q.get('utm_medium')||'');
  const same=ref.replace(/^www\./,'')===location.hostname.replace(/^www\./,'');
  const channel=paid?'paid':q.has('utm_source')||q.has('utm_medium')||q.has('utm_campaign')?'campaign':
    /^(www\.)?google\.(com|com\.my|com\.sg|co\.uk|co\.in|com\.au)$/.test(ref)?'google':same?'internal':ref?'referral':'unknown';
  let session={entry:page(),channel,at:Date.now()};
  try{
    const old=JSON.parse(sessionStorage.getItem('affiliate-entry-v1')||'null');
    if(channel==='internal'&&old&&Date.now()>=old.at&&Date.now()-old.at<1800000)session=old;
    sessionStorage.setItem('affiliate-entry-v1',JSON.stringify(session));
  }catch{}
  window.partnerRoute=function(href,kind){
    try{
      const url=new URL(href,location.href),code=routes[url.hostname+url.pathname];
      if(!code||!/^https?:$/.test(url.protocol)||navigator.globalPrivacyControl||navigator.doNotTrack==='1')return href;
      const fresh=Date.now()-session.at<1800000;
      const src=fresh?session.channel:'unknown',entry=fresh?allowed(session.entry):page();
      const row=[code,src,entry,page(),kind];
      const endpoint=site==='my4d'?'https://trustify.co/api/partner-count':'/api/partner-count';
      fetch(endpoint,{method:'POST',credentials:'omit',referrerPolicy:'no-referrer',keepalive:true,body:JSON.stringify(row)}).catch(()=>{});
      url.searchParams.set('utm_source',site);
      url.searchParams.set('utm_medium','affiliate');
      url.searchParams.set('utm_content',[src,entry,page(),kind].join('~'));
      return url.href;
    }catch{return href}
  };
  function handle(e){
    if(!e.isTrusted||e.defaultPrevented||e.button>1)return;
    const a=e.target.closest('a[href]');
    if(!a||a.hasAttribute('data-guide-referral'))return;
    const old=a.href,tagged=window.partnerRoute(old,'click');
    if(old!==tagged){a.href=tagged;setTimeout(()=>{if(a.href===tagged)a.href=old},0)}
  }
  document.addEventListener('click',handle,true);
  document.addEventListener('auxclick',handle,true);
})();

(function () {
  'use strict';

  const STORAGE_KEY = 'my4d.theme';
  const VALID = new Set(['auto', 'light', 'dark']);
  const media = window.matchMedia('(prefers-color-scheme: dark)');

  function savedPreference() {
    try {
      const value = localStorage.getItem(STORAGE_KEY);
      return VALID.has(value) ? value : 'auto';
    } catch (_) {
      return 'auto';
    }
  }

  function applyTheme(preference) {
    const resolved = preference === 'auto' ? (media.matches ? 'dark' : 'light') : preference;
    document.documentElement.dataset.themePreference = preference;
    document.documentElement.dataset.theme = resolved;
    document.documentElement.style.colorScheme = resolved;
  }

  function savePreference(preference) {
    try {
      if (preference === 'auto') localStorage.removeItem(STORAGE_KEY);
      else localStorage.setItem(STORAGE_KEY, preference);
    } catch (_) {}
    applyTheme(preference);
  }

  applyTheme(savedPreference());

  function mountControl() {
    if (document.querySelector('[data-theme-control]')) return;
    const label = document.createElement('label');
    label.className = 'theme-control';
    label.dataset.themeControl = '';
    label.innerHTML = '<span>Theme</span><select aria-label="Colour theme"><option value="auto">System</option><option value="light">Light</option><option value="dark">Dark</option></select>';
    const select = label.querySelector('select');
    select.value = savedPreference();
    select.addEventListener('change', () => savePreference(select.value));
    document.body.appendChild(label);
  }

  function ensureLocale() {
    if (window.SiteLocale || document.querySelector('script[data-site-locale-loader]')) return;
    const script = document.createElement('script');
    script.src = '/assets/site-locale.js?v=20261223';
    script.dataset.siteLocaleLoader = '';
    document.head.appendChild(script);
  }

  const systemChanged = () => {
    if (savedPreference() === 'auto') applyTheme('auto');
  };
  if (typeof media.addEventListener === 'function') media.addEventListener('change', systemChanged);
  else if (typeof media.addListener === 'function') media.addListener(systemChanged);

  function boot() { mountControl(); ensureLocale(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
