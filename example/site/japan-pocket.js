/* A self-contained extension of the existing scrapbook pocket dialog. */
(() => {
  if (typeof guideContent !== 'function' || typeof japanPocketData === 'undefined') return;
  const data = japanPocketData;
  let chapter = 'home', query = '', saved = new Set();
  try { saved = new Set(JSON.parse(localStorage.getItem('japan-pocket-saved-v1') || '[]')); } catch {}
  const escape = value => E(String(value ?? ''));
  const category = id => data.categories.find(c => c.id === id);
  const sourceLinks = item => item.sources.map(id => data.sources[id]).filter(Boolean).map(s => `<a href="${escape(s.url)}" target="_blank" rel="noopener">${escape(s.label)} ↗</a>`).join('');
  const card = item => {
    const c = category(item.category);
    return `<details class="jp-note tone-${c.tone}" data-jp-note="${item.id}"><summary><span class="jp-note-heading"><small>${escape(item.tag || c.title)}</small><strong>${escape(item.title)}</strong><span>${escape(item.summary)}</span></span><span class="jp-expand" aria-hidden="true">＋</span></summary><div class="jp-note-body"><ul>${item.points.map(p=>`<li>${escape(p)}</li>`).join('')}</ul><footer><button data-jp-save="${item.id}" aria-pressed="${saved.has(item.id)}">${saved.has(item.id) ? '♥ 已夹进书签' : '♡ 夹进书签'}</button><div>${sourceLinks(item)}</div></footer></div></details>`;
  };
  function phraseContent() {
    const groups = [...new Set(journalCulture.phrases.map(p=>p.category))];
    return `<div class="jp-phrase-help">遇到需要的时候，点「大字出示」给对方看。常用语保留中文、日文和罗马音。</div><nav class="phrase-categories" aria-label="日语场景"><button data-jp-phrases-all class="selected">全部</button>${groups.map(c=>`<button data-phrase-category="${escape(c)}">${escape(c)}</button>`).join('')}</nav><div class="phrase-list">${journalCulture.phrases.map((p,i)=>`<article data-phrase-group="${escape(p.category)}"><small>${escape(p.category)}</small><h3>${escape(p.zh)}</h3><p lang="ja">${escape(p.ja)}</p><p class="romaji">${escape(p.romaji)}</p><div><button data-show-phrase="${i}">大字出示 ↗</button><button data-copy-phrase="${i}" aria-label="复制日语：${escape(p.zh)}">复制</button></div></article>`).join('')}</div>`;
  }
  function homeContent() {
    const today = typeof activeDay === 'string' ? activeDay : 'day-1';
    const recommendations = data.items.filter(x=>x.days.includes(today)).slice(0,3);
    return `<section id="jp-currency" class="jp-welcome jp-currency" aria-labelledby="jp-currency-title"><header class="jp-fx-heading"><div><span class="jp-script">A little yen, a little joy.</span><h3 id="jp-currency-title">日元 × 人民币</h3><p>看到心动的小物，先算一下多少钱。</p></div><span class="jp-fx-stamp" aria-hidden="true">JPY<br>↔<br>RMB</span></header><div class="jp-fx-fields"><label class="jp-fx-field"><span>日元 <b>JPY</b></span><div><i aria-hidden="true">¥</i><input data-currency="JPY" aria-label="日元金额" aria-describedby="jp-fx-status" inputmode="decimal" type="text" maxlength="18" autocomplete="off" value="1000" placeholder="输入金额"></div></label><span class="jp-fx-arrow" aria-hidden="true">↔</span><label class="jp-fx-field jp-fx-rmb"><span>人民币 <b>RMB</b></span><div><i aria-hidden="true">¥</i><input data-currency="CNY" aria-label="人民币金额" aria-describedby="jp-fx-status" inputmode="decimal" type="text" maxlength="18" autocomplete="off" placeholder="等待汇率"></div></label></div><div class="jp-fx-presets" aria-label="常用日元金额"><button data-fx-amount="1000">¥1,000</button><button data-fx-amount="5000">¥5,000</button><button data-fx-amount="10000">¥10,000</button><small>两边都可以输入</small></div><footer class="jp-fx-footer"><div><strong data-fx-rate>获取最新参考汇率…</strong><span data-fx-date>等待汇率数据</span></div><button data-fx-refresh>↻ 刷新</button></footer><p id="jp-fx-status" data-fx-status role="status">正在检查最新汇率…</p><p class="jp-fx-note">每日参考汇率 · <a href="https://frankfurter.dev/" target="_blank" rel="noopener">Frankfurter</a><br>周末及休市日沿用最近公布值，支付金额以银行或支付平台为准。</p></section><div class="jp-quick"><button data-jp-chapter="transit"><span>🚃</span><b>怎么坐车</b><small>车票 · 换乘</small></button><button data-jp-chapter="language"><span>💬</span><b>怎么开口</b><small>日语大字卡</small></button><button data-jp-chapter="safety"><span>🆘</span><b>需要帮助</b><small>紧急号码</small></button></div><div class="jp-chapter-heading"><h4>今天先翻这几页</h4><span>1 / ${Number(today.split('-')[1]) + 2}</span></div><div class="jp-notes">${(recommendations.length?recommendations:data.items.filter(x=>['family','tax','ic'].includes(x.id))).map(card).join('')}</div><h4 class="jp-index-title">翻开一本小攻略</h4><div class="jp-index">${data.categories.map((c,i)=>`<button class="tone-${c.tone}" data-jp-chapter="${c.id}"><span>${c.emoji}</span><div><b>${c.title}</b><small>${c.subtitle}</small></div><i>${String(i+1).padStart(2,'0')} ↗</i></button>`).join('')}</div><p class="jp-attribution">根据 <a href="${escape(data.sourceSkill)}" target="_blank" rel="noopener">官方旅游入口</a> 整理，示例指南请在实际使用时补充并核查。<br>资料核对：${data.checkedAt} · 票价、营业、预约与天气出发前再查。</p>`;
  }
  function emergencyPanel() {
    return `<div class="jp-emergency"><p>遇到立即危险时，先联系当地紧急服务</p><div><a href="tel:110"><small>警察</small><strong>110</strong></a><a href="tel:119"><small>火警 / 救护车</small><strong>119</strong></a></div><a class="jp-hotline" href="tel:+815038162787"><b>JNTO 旅客热线</b><span>050-3816-2787 ↗</span><small>24 小时 · 中文 / English / 한국어</small></a><p>点击会打开拨号界面。数据型 eSIM 可能不能通话，可请附近工作人员协助。</p></div>`;
  }
  function results() {
    const q = query.trim().toLocaleLowerCase();
    if (q) {
      const matches = data.items.filter(x=>[x.title,x.summary,...x.points].join(' ').toLocaleLowerCase().includes(q));
      const phrases = journalCulture.phrases.filter(p=>[p.zh,p.ja,p.romaji].join(' ').toLocaleLowerCase().includes(q));
      return `<div class="jp-chapter-heading"><h3>找到 ${matches.length + phrases.length} 条</h3><button data-jp-clear>清除搜索</button></div>${matches.length?`<div class="jp-notes">${matches.map(card).join('')}</div>`:''}${phrases.length?`<button class="jp-language-result" data-jp-chapter="language">💬 常用日语里有 ${phrases.length} 条相关表达 →</button>`:''}${!matches.length&&!phrases.length?'<div class="jp-empty"><span>🔎</span><h4>还没有这条笔记</h4><p>试试「退税」「换乘」「温泉」或「古着」。</p></div>':''}`;
    }
    if (chapter === 'home') return homeContent();
    if (chapter === 'language') return phraseContent();
    const c = category(chapter), entries = chapter === 'saved' ? data.items.filter(x=>saved.has(x.id)) : data.items.filter(x=>x.category===chapter);
    return `<div class="jp-chapter-heading"><div><h3>${c?`${c.emoji} ${c.title}`:'♡ 我的书签'}</h3><p>${c?c.subtitle:'只保存在这台设备，可随时取消。'}</p></div><span>${entries.length} 条</span></div>${chapter==='safety'?emergencyPanel():''}${chapter==='library'?'<p class="jp-library-note">这些是更完整的日本旅行灵感，未加入本次八日行程。店铺与活动需要在决定前重新确认。</p>':''}<div class="jp-notes">${entries.map(card).join('')}</div>${!entries.length?'<div class="jp-empty"><span>📎</span><h4>把有用的那页夹起来</h4><p>展开任意笔记，点「夹进书签」，下次就能在这里找到。</p></div>':''}`;
  }
  guideContent = function() {
    return `<div id="japan-pocket"><div class="jp-topline"><span>日本旅行随身册</span><small>新年 · 2030</small></div><label class="jp-search"><span aria-hidden="true">⌕</span><input id="jp-search" type="search" placeholder="找退税、换乘、温泉、古着…" aria-label="搜索随身册" value="${escape(query)}" maxlength="80" autocomplete="off"></label><nav class="jp-tabs" aria-label="随身册章节"><button data-jp-chapter="home" aria-pressed="${chapter==='home'}">小册首页</button>${data.categories.map(c=>`<button data-jp-chapter="${c.id}" aria-pressed="${chapter===c.id}">${c.emoji} ${c.title}</button>`).join('')}<button data-jp-chapter="saved" aria-pressed="${chapter==='saved'}">♡ 书签</button></nav><div id="jp-results" aria-live="polite">${results()}</div><p id="jp-feedback" role="status"></p></div>`;
  };
  function draw(focus = true) {
    document.getElementById('pocket-content').innerHTML = guideContent();
    const dialog = document.querySelector('#pocket-dialog>section');
    if (focus) {
      dialog.scrollTop = 0;
      document.querySelector(`.jp-tabs [data-jp-chapter="${chapter}"]`)?.focus({preventScroll:true});
    }
  }
  document.addEventListener('input', e=>{
    if(e.target.id!=='jp-search')return;
    query=e.target.value;
    document.getElementById('jp-results').innerHTML=results();
  });
  document.addEventListener('click',e=>{
    const nav=e.target.closest('[data-jp-chapter]');
    if(nav){chapter=nav.dataset.jpChapter;query='';draw();return;}
    if(e.target.closest('[data-jp-clear]')){query='';draw(false);document.getElementById('jp-search').focus();return;}
    const bookmark=e.target.closest('[data-jp-save]');
    if(bookmark){const id=bookmark.dataset.jpSave;saved.has(id)?saved.delete(id):saved.add(id);let persisted=true;try{localStorage.setItem('japan-pocket-saved-v1',JSON.stringify([...saved]));}catch{persisted=false;}
      bookmark.setAttribute('aria-pressed',String(saved.has(id)));bookmark.textContent=saved.has(id)?'♥ 已夹进书签':'♡ 夹进书签';document.getElementById('jp-feedback').textContent=persisted?(saved.has(id)?'已保存到这台设备。':'已取消书签。'):'当前浏览器无法保存，书签仅在本次打开时有效。';return;}
    if(e.target.closest('[data-jp-phrases-all]')){document.querySelectorAll('[data-phrase-group]').forEach(x=>x.hidden=false);document.querySelectorAll('.phrase-categories button').forEach(x=>x.classList.toggle('selected',x.hasAttribute('data-jp-phrases-all')));return;}
    if(e.target.closest('[data-phrase-category]'))document.querySelector('[data-jp-phrases-all]')?.classList.remove('selected');
    if(e.target.closest('[data-return-phrases]')){e.stopImmediatePropagation();chapter='language';query='';draw();}
  },true);
  // Include search fields and native accordion summaries in the dialog focus loop.
  document.addEventListener('keydown',e=>{
    if(e.key!=='Tab'||!document.querySelector('#japan-pocket')||!document.getElementById('pocket-dialog').classList.contains('is-open'))return;
    const nodes=[...document.querySelectorAll('#pocket-dialog button,#pocket-dialog a[href],#pocket-dialog input,#pocket-dialog summary')].filter(n=>n.getClientRects().length&&!n.disabled);
    if(e.shiftKey&&document.activeElement===nodes[0]){e.preventDefault();nodes.at(-1)?.focus();}else if(!e.shiftKey&&document.activeElement===nodes.at(-1)){e.preventDefault();nodes[0]?.focus();}
    e.stopImmediatePropagation();
  },true);
})();
