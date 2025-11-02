/* App.js */
(() => {
  const apiBase = (window.__AKSI_API__ || 'http://localhost:8000/api');
  let jwt = null;
  const $ = (sel) => document.querySelector(sel);
  const bodyEl = $('#results-body');
  const loginRes = $('#login-result');
  function renderRows(obj){
    bodyEl.innerHTML = '';
    Object.entries(obj||{}).forEach(([k,v],i)=>{
      const tr = document.createElement('tr');
      tr.innerHTML = `<td>${i+1}</td><td>${k}</td><td>${typeof v==='object'?JSON.stringify(v):String(v)}</td>`;
      bodyEl.append(tr);
    });
  }
  async function call(path, method='GET', data){
    const headers = {'Content-Type':'application/json'};
    if(jwt) headers['Authorization'] = 'Bearer '+jwt;
    const res = await fetch(apiBase + path, {method, headers, body: data?JSON.stringify(data):undefined});
    const text = await res.text();
    let json; try{json=JSON.parse(text)}catch{json={raw:text}}
    if(!res.ok) throw new Error(json.detail || res.statusText || text);
    return json;
  }
  $('#nav-status').addEventListener('click', async ()=>{ try{ renderRows(await call('/status')); }catch(e){ alert(e.message); } });
  $('#nav-demo').addEventListener('click', async ()=>{ try{ renderRows(await call('/demo')); }catch(e){ alert(e.message); } });
  $('#btn-login').addEventListener('click', async ()=>{
    try{ const r=await call('/auth/login','POST',{password: $('#admin-password').value||''}); jwt=r.token; loginRes.textContent='Токен получен'; loginRes.style.color='#7CFC00'; }
    catch(e){ loginRes.textContent='Ошибка: '+e.message; loginRes.style.color='#ff6b6b'; }
  });
  $('#btn-process').addEventListener('click', async ()=>{
    let payload;
    try{ payload = JSON.parse($('#payload').value||'{}'); }catch{ return alert('Введите валидный JSON'); }
    try{ const r=await call('/process','POST',payload); document.querySelector('#process-result').textContent = JSON.stringify(r,null,2); }
    catch(e){ document.querySelector('#process-result').textContent = 'Ошибка: '+e.message; }
  });
})();
