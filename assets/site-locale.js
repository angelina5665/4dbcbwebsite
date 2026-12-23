(function () {
  'use strict';
  const KEY = '4dvip88.language';
  const codes = { en: 'en-MY', zh: 'zh-Hans', ms: 'ms-MY' };
  const copy = {
    en: {
      results:'Results', home:'Home', dictionary:'Dictionary', history:'Prize history', language:'Language', search:'Search', clear:'Clear', category:'Category', length:'Code length',
      sourceUse:'Source and use', disclaimer:'Disclaimer', privacy:'Privacy', loading:'Loading entries…',
      dictEyebrow:'PUBLISHED SOURCE REFERENCE', dictTitle:'3D & 4D Dictionary', dictIntro:'Look up a published code or name in English and Chinese. These entries describe traditional associations; they do not predict future results.',
      dictSearch:'Search entries', dictQuery:'Number, English name, or Chinese name', dictPlaceholder:'e.g. 0003, snake, 蛇', dictAll:'All categories', dictDream:'Dream Numbers', dictZodiac:'Zodiac Numbers', dictFestive:'Festive Numbers', dictBoth:'3D and 4D', dict3:'3D only', dict4:'4D only', dictHint:'A full 3D or 4D code matches exactly. One or two digits find codes beginning with those digits. Leading zeros are preserved.', dictEntries:'Dictionary entries', dictMore:'Show more entries',
      dictSource:'Entries are from <a href="https://www.damacai.com.my/numbers-dictionary" target="_blank" rel="noopener noreferrer">Da Ma Cai’s published Numbers Dictionary</a>, republished here with site-owner-confirmed permission on 17 September 2026. Each card links to its Da Ma Cai source. Pictures come from Da Ma Cai’s published image hosts where available; some categories have no picture. This site is independent of Da Ma Cai.',
      dictCaution:'These are cultural and historical associations for reference. They do not improve the chance of winning or represent predictions. When a picture loads, the source image host receives a normal browser request for that file.',
      sourceLink:'Da Ma Cai source ↗', noImage:'No picture for this entry', imageUnavailable:'Source picture unavailable', sourceEntry:'Source entry', bilingual:'Bilingual feed', bothPages:'Both language pages', englishPage:'English page', chinesePage:'Chinese page', showing:'Showing {shown} of {total} matching entries.', noMatches:'No matching entries. Try another name, code, or filter.', noResults:'No results found. Full 3D and 4D codes match exactly; shorter number searches match code prefixes.', loadError:'The dictionary could not be loaded. Please try again later.',
      historyEyebrow:'RETAINED DRAW REFERENCE', historyTitle:'4D prize history', historyIntro:'Search the limited retained archive by an exact four-digit code, draw date, or operator. Ordinary 4D prize tiers are not Jackpot wins.', historySearch:'Search retained results', historyNumber:'Four-digit number', historyNumberPlaceholder:'e.g. 0063', historyDate:'Draw date', historyOperator:'Operator', historyTier:'Prize tier', historyAllDates:'All retained dates', historyAllOperators:'All three operators', historyAllTiers:'All standard tiers', historyFirst:'1st prize (standard 4D)', historySecond:'2nd prize', historyThird:'3rd prize', historySpecial:'Special prize', historyConsolation:'Consolation prize', historyJackpot:'Jackpot — verified winners only', historyResults:'Matched prize records', historyLoading:'Loading retained records…', historyCount:'Showing {shown} of {total} retained records.', historyNoMatch:'No match in the retained dates. This is not a claim about other draws.', historyInvalid:'Enter exactly four digits, including any leading zero.', historyDraw:'Draw', historyDrawNo:'Draw no.', historyArchive:'Dated archive', historySourceTitle:'Source, permission and coverage', historyCoverage:'Coverage: 5–6 September 2026 only, for Magnum 4D, Sports Toto 4D and Da Ma Cai 4D. Gaps and other dates are not searched.', historySource:'Source: retained 4DVIP88 result files, compared with <a href="https://4d4d.co/" target="_blank" rel="noopener noreferrer">4d4d.co</a> historical pages on 8 September 2026. This is same-source corroboration, not independent operator certification. <a href="/methodology.html">Read the method.</a>', historyLicence:'Republishing permission: site owner reports that leadership obtained approval for result information. No public licence text or provider endorsement is claimed. Verify important information with the operator.', historyJackpotNotice:'Verified Jackpot-winner records are not available in this retained archive. A standard 4D first prize does not establish a Jackpot win. Check the operators’ official histories:', historyOfficial:'Official histories', historyLoadError:'The retained history could not be loaded. Try again later.',
      sponsor:'Sponsored · BCB88', closeSponsor:'Dismiss sponsored banner', sponsorAlt:'BCB88 approved promotional creative',
      homeResult:'Result', homeCheck:'Check', homePlaceholder:'Check your number — e.g. 1234', homeBackTop:'Back to top', homeLatest:'4D Result | 4D Toto | Magnum 4D | Damacai', homeCompare:'Check 4D Live', homeWhen:'What time is the 4D result today?', homeDisclaimer:'Disclaimer',
      homeP1:'Check the latest available <b>4D result</b> in Malaysia by provider and draw date. The numbers shown here are for reference. A provider card can remain on an earlier draw until newer results are available.',
      homeP2:'Compare <a href="/magnum-4d-results/">Magnum 4D results</a>, <a href="/da-ma-cai-results/">Da Ma Cai results</a> and <a href="/sports-toto-4d-results/">Sports Toto results</a> by provider, draw date and prize group. For an earlier draw, browse the <a href="/past-results/">available past results</a> and check which dates have been retained.',
      homeP3:'Adakah anda ingin mengetahui <a href="/ms/" lang="ms">keputusan 4D terkini</a>? Laman web kami menyediakan kemas kini terkini untuk rujukan sahaja. Kami memaparkan keputusan daripada pembekal utama supaya anda boleh menyemak maklumat dengan mudah.',
      homeP4:'4D draws usually take place in the evening (Malaysia time). Website updates can be delayed. Read <a href="/methodology.html">how results are checked and updated</a> and use the date on each card.',
      homeP5:'Results shown here are for reference only. Please verify with the official operators. This site is not affiliated with Magnum, Sports Toto, Da Ma Cai, Cash Sweep, Sabah 88, STC or Singapore Pools. Play responsibly — 21 and above only.'
    },
    zh: {
      results:'开彩结果', home:'首页', dictionary:'号码辞典', history:'历史奖号', language:'语言', search:'搜索', clear:'清除', category:'类别', length:'号码位数', sourceUse:'来源与使用说明', disclaimer:'免责声明', privacy:'隐私', loading:'正在加载条目…',
      dictEyebrow:'已发布资料参考', dictTitle:'3D 与 4D 号码辞典', dictIntro:'按 3D 或 4D 号码、英文名称或中文名称查找已发布条目。这些是传统联想，不预测未来开奖结果。', dictSearch:'搜索条目', dictQuery:'号码、英文名称或中文名称', dictPlaceholder:'例如 0003、snake、蛇', dictAll:'所有类别', dictDream:'梦境号码', dictZodiac:'生肖号码', dictFestive:'节庆号码', dictBoth:'3D 和 4D', dict3:'仅 3D', dict4:'仅 4D', dictHint:'完整的 3 位或 4 位号码须精确匹配；输入 1–2 位可查找相同开头的号码。前导零会保留。', dictEntries:'辞典条目', dictMore:'显示更多条目',
      dictSource:'条目来自 <a href="https://www.damacai.com.my/numbers-dictionary" target="_blank" rel="noopener noreferrer">Da Ma Cai 已发布的号码辞典</a>；本站负责人确认获准于 2026 年 9 月 17 日转载。每张卡片都有来源链接。可用图片来自 Da Ma Cai 图片主机；部分类别没有图片。本站与 Da Ma Cai 无隶属关系。', dictCaution:'这些文化和历史联想仅供参考，不会提高中奖机会，也不是预测。加载图片时，浏览器会向来源图片主机发出正常请求。', sourceLink:'Da Ma Cai 来源 ↗', noImage:'此条目没有图片', imageUnavailable:'来源图片无法加载', sourceEntry:'来源条目', bilingual:'双语资料', bothPages:'双语页面', englishPage:'英文页面', chinesePage:'中文页面', showing:'显示 {shown} / {total} 个匹配条目。', noMatches:'没有匹配条目，请尝试其他名称、号码或筛选条件。', noResults:'没有结果。完整 3D/4D 号码须精确匹配；较短数字按前缀查找。', loadError:'辞典暂时无法加载，请稍后重试。',
      historyEyebrow:'保留的开彩资料', historyTitle:'4D 历史奖号', historyIntro:'按完整四位号码、开彩日期或运营商查询有限的保留资料。普通 4D 奖项不等于 Jackpot 中奖。', historySearch:'搜索保留结果', historyNumber:'四位号码', historyNumberPlaceholder:'例如 0063', historyDate:'开彩日期', historyOperator:'运营商', historyTier:'奖项类别', historyAllDates:'所有保留日期', historyAllOperators:'全部三家运营商', historyAllTiers:'所有普通奖项', historyFirst:'头奖（普通 4D）', historySecond:'二奖', historyThird:'三奖', historySpecial:'特别奖', historyConsolation:'安慰奖', historyJackpot:'Jackpot——仅限已核实中奖', historyResults:'匹配奖号', historyLoading:'正在加载保留资料…', historyCount:'显示 {shown} / {total} 条保留记录。', historyNoMatch:'保留日期内没有匹配记录；这不代表其他日期的情况。', historyInvalid:'请输入完整四位数字，包括前导零。', historyDraw:'开彩日期', historyDrawNo:'期号', historyArchive:'按日期查看', historySourceTitle:'来源、转载许可与覆盖范围', historyCoverage:'覆盖范围仅为 2026 年 9 月 5–6 日的 Magnum 4D、Sports Toto 4D 和 Da Ma Cai 4D；其他日期不在本次搜索内。', historySource:'来源：4DVIP88 保留的结果文件，于 2026 年 9 月 8 日与 <a href="https://4d4d.co/" target="_blank" rel="noopener noreferrer">4d4d.co</a> 历史页面核对。这是同源核对，并非运营商独立认证。<a href="/methodology.html">阅读方法说明。</a>', historyLicence:'转载许可：网站负责人表示管理层已取得结果资料的转载批准。本站不宣称有公开许可文本或运营商背书。重要资料请向运营商核实。', historyJackpotNotice:'保留资料中没有已核实的 Jackpot 中奖者记录。普通 4D 头奖不能证明 Jackpot 中奖。请查询运营商官方历史：', historyOfficial:'官方历史页面', historyLoadError:'历史资料无法加载，请稍后重试。', sponsor:'赞助内容 · BCB88', closeSponsor:'关闭赞助横幅', sponsorAlt:'BCB88 已批准的宣传图片',
      homeResult:'开彩结果', homeCheck:'查询', homePlaceholder:'输入四位号码，例如 1234', homeBackTop:'回到顶部', homeLatest:'最新可用结果', homeCompare:'比较运营商结果', homeWhen:'今天的 4D 开彩时间？', homeDisclaimer:'免责声明', homeP1:'按运营商和开彩日期查看马来西亚最新可用的 <b>4D 结果</b>。号码仅供参考；在较新结果尚未取得前，运营商卡片可能显示较早日期。', homeP2:'按运营商、开彩日期及奖项比较 <a href="/magnum-4d-results/">Magnum 4D</a>、<a href="/da-ma-cai-results/">Da Ma Cai</a> 与 <a href="/sports-toto-4d-results/">Sports Toto</a>。查看 <a href="/past-results/">已保留的历史结果</a>，了解可用日期。', homeP3:'您可在 <a href="/ms/" lang="ms">马来语页面</a> 查看 4D 结果。所有资料仅供参考，请与运营商核实。', homeP4:'4D 通常在马来西亚时间傍晚开奖。网站更新可能延迟，请阅读 <a href="/methodology.html">结果核对方法</a> 并查看每张卡片的日期。', homeP5:'结果仅供参考。重要资料请向运营商核实。本站与 Magnum、Sports Toto、Da Ma Cai、Cash Sweep、Sabah 88、STC 或 Singapore Pools 无隶属关系。请理性参与；仅限 21 岁及以上。'
    },
    ms: {
      results:'Keputusan', home:'Laman utama', dictionary:'Kamus nombor', history:'Sejarah hadiah', language:'Bahasa', search:'Cari', clear:'Kosongkan', category:'Kategori', length:'Panjang nombor', sourceUse:'Sumber dan penggunaan', disclaimer:'Penafian', privacy:'Privasi', loading:'Memuatkan entri…',
      dictEyebrow:'RUJUKAN SUMBER DITERBITKAN', dictTitle:'Kamus Nombor 3D & 4D', dictIntro:'Cari kod terbitan atau nama dalam bahasa Inggeris dan Cina. Entri ini menerangkan kaitan tradisional, bukan ramalan keputusan akan datang.', dictSearch:'Cari entri', dictQuery:'Nombor, nama Inggeris atau nama Cina', dictPlaceholder:'cth. 0003, snake, 蛇', dictAll:'Semua kategori', dictDream:'Nombor mimpi', dictZodiac:'Nombor zodiak', dictFestive:'Nombor perayaan', dictBoth:'3D dan 4D', dict3:'3D sahaja', dict4:'4D sahaja', dictHint:'Kod lengkap 3D atau 4D mesti sepadan tepat. Satu atau dua digit mencari kod yang bermula dengan digit tersebut. Sifar di hadapan dikekalkan.', dictEntries:'Entri kamus', dictMore:'Tunjuk lebih banyak',
      dictSource:'Entri berasal daripada <a href="https://www.damacai.com.my/numbers-dictionary" target="_blank" rel="noopener noreferrer">Kamus Nombor terbitan Da Ma Cai</a>, diterbitkan semula dengan kebenaran yang disahkan oleh pemilik laman pada 17 September 2026. Setiap kad memaut kepada sumber Da Ma Cai. Gambar yang tersedia dimuat daripada hos imej Da Ma Cai; sesetengah kategori tiada gambar. Laman ini bebas daripada Da Ma Cai.', dictCaution:'Kaitan budaya dan sejarah ini hanya untuk rujukan. Ia tidak meningkatkan peluang menang dan bukan ramalan. Apabila gambar dimuatkan, hos sumber menerima permintaan pelayar biasa.', sourceLink:'Sumber Da Ma Cai ↗', noImage:'Tiada gambar untuk entri ini', imageUnavailable:'Gambar sumber tidak tersedia', sourceEntry:'Entri sumber', bilingual:'Suapan dwibahasa', bothPages:'Kedua-dua halaman bahasa', englishPage:'Halaman Inggeris', chinesePage:'Halaman Cina', showing:'Memaparkan {shown} daripada {total} entri sepadan.', noMatches:'Tiada entri sepadan. Cuba nama, kod atau penapis lain.', noResults:'Tiada hasil. Kod penuh 3D/4D mesti sepadan tepat; carian nombor pendek menggunakan awalan.', loadError:'Kamus tidak dapat dimuatkan. Sila cuba lagi kemudian.',
      historyEyebrow:'RUJUKAN CABUTAN TERSIMPAN', historyTitle:'Sejarah hadiah 4D', historyIntro:'Cari arkib terhad mengikut kod empat digit yang tepat, tarikh cabutan atau operator. Hadiah 4D biasa bukan kemenangan Jackpot.', historySearch:'Cari keputusan tersimpan', historyNumber:'Nombor empat digit', historyNumberPlaceholder:'cth. 0063', historyDate:'Tarikh cabutan', historyOperator:'Operator', historyTier:'Kategori hadiah', historyAllDates:'Semua tarikh tersimpan', historyAllOperators:'Ketiga-tiga operator', historyAllTiers:'Semua hadiah biasa', historyFirst:'Hadiah pertama (4D biasa)', historySecond:'Hadiah kedua', historyThird:'Hadiah ketiga', historySpecial:'Hadiah khas', historyConsolation:'Hadiah saguhati', historyJackpot:'Jackpot — pemenang disahkan sahaja', historyResults:'Rekod hadiah sepadan', historyLoading:'Memuatkan rekod tersimpan…', historyCount:'Memaparkan {shown} daripada {total} rekod tersimpan.', historyNoMatch:'Tiada padanan dalam tarikh tersimpan. Ini bukan dakwaan tentang cabutan lain.', historyInvalid:'Masukkan tepat empat digit, termasuk sifar di hadapan.', historyDraw:'Cabutan', historyDrawNo:'No. cabutan', historyArchive:'Arkib bertarikh', historySourceTitle:'Sumber, kebenaran dan liputan', historyCoverage:'Liputan: 5–6 September 2026 sahaja, bagi Magnum 4D, Sports Toto 4D dan Da Ma Cai 4D. Tarikh lain tidak dicari.', historySource:'Sumber: fail keputusan tersimpan 4DVIP88, dibandingkan dengan halaman sejarah <a href="https://4d4d.co/" target="_blank" rel="noopener noreferrer">4d4d.co</a> pada 8 September 2026. Ini semakan sumber yang sama, bukan pengesahan bebas operator. <a href="/methodology.html">Baca kaedah.</a>', historyLicence:'Kebenaran terbit semula: pemilik laman menyatakan pihak pengurusan telah memperoleh kelulusan untuk maklumat keputusan. Tiada teks lesen awam atau sokongan operator didakwa. Sahkan maklumat penting dengan operator.', historyJackpotNotice:'Rekod pemenang Jackpot yang disahkan tidak terdapat dalam arkib tersimpan ini. Hadiah pertama 4D biasa tidak membuktikan kemenangan Jackpot. Semak sejarah rasmi operator:', historyOfficial:'Sejarah rasmi', historyLoadError:'Sejarah tersimpan tidak dapat dimuatkan. Cuba lagi kemudian.', sponsor:'Ditaja · BCB88', closeSponsor:'Tutup sepanduk tajaan', sponsorAlt:'Kreatif promosi BCB88 yang diluluskan',
      homeResult:'Keputusan', homeCheck:'Semak', homePlaceholder:'Semak nombor anda — cth. 1234', homeBackTop:'Kembali ke atas', homeLatest:'Keputusan terkini yang tersedia', homeCompare:'Bandingkan keputusan operator', homeWhen:'Pukul berapa keputusan 4D hari ini?', homeDisclaimer:'Penafian', homeP1:'Semak <b>keputusan 4D</b> Malaysia terkini yang tersedia mengikut operator dan tarikh cabutan. Nombor ini untuk rujukan; kad operator mungkin masih menunjukkan cabutan terdahulu sehingga keputusan baharu tersedia.', homeP2:'Bandingkan <a href="/magnum-4d-results/">keputusan Magnum 4D</a>, <a href="/da-ma-cai-results/">Da Ma Cai</a> dan <a href="/sports-toto-4d-results/">Sports Toto</a> mengikut operator, tarikh dan kategori hadiah. Lihat <a href="/past-results/">keputusan lampau yang tersedia</a> untuk tarikh yang disimpan.', homeP3:'Ingin mengetahui <a href="/ms/" lang="ms">keputusan 4D terkini</a>? Laman ini menyediakan maklumat untuk rujukan sahaja. Sahkan maklumat penting dengan operator.', homeP4:'Cabutan 4D lazimnya berlangsung pada waktu petang (waktu Malaysia). Kemas kini laman mungkin tertangguh. Baca <a href="/methodology.html">cara keputusan disemak</a> dan rujuk tarikh pada setiap kad.', homeP5:'Keputusan hanya untuk rujukan. Sahkan dengan operator rasmi. Laman ini tidak bergabung dengan Magnum, Sports Toto, Da Ma Cai, Cash Sweep, Sabah 88, STC atau Singapore Pools. Bermain secara bertanggungjawab — untuk umur 21 tahun ke atas sahaja.'
    }
  };
  Object.assign(copy.en,{dictionaryCta:'Explore the 3D & 4D Dictionary',guideCta:'Payout & How to Bet Guide',payoutCta:'Payout Table',betCta:'How to Bet Guide',dictionaryCtaNotice:'The Dictionary shortcut may take you to our sponsored banner partner.'});
  Object.assign(copy.zh,{dictionaryCta:'查看 3D 与 4D 号码辞典',guideCta:'奖金与下注指南',payoutCta:'奖金表',betCta:'如何下注指南',dictionaryCtaNotice:'号码辞典快捷按钮可能会带您前往赞助横幅合作伙伴。'});
  Object.assign(copy.ms,{dictionaryCta:'Terokai Kamus 3D & 4D',guideCta:'Panduan Bayaran & Cara Bertaruh',payoutCta:'Jadual Bayaran',betCta:'Panduan Cara Bertaruh',dictionaryCtaNotice:'Pintasan Kamus mungkin membawa anda ke rakan kongsi sepanduk tajaan kami.'});
  Object.assign(copy.en,{historyMore:'Show more records',homeDraw:'Draw {date} ({day}) · updated {updated}',homeInProgress:'Draw in progress — results appear here as they are announced',homeNextDraw:'Next draw: {day} 7:00pm — in {left}',homeFound:'{number} found in: {providers}',homeNotFound:'{number} — not in this draw’s results',homeLoading:'Results are loading',homeCouldNotLoad:'We could not load the latest results just now. Please refresh in a moment.'});
  Object.assign(copy.zh,{historyMore:'显示更多记录',homeDraw:'开彩 {date}（{day}）· 更新于 {updated}',homeInProgress:'正在开彩——结果公布后会显示于此',homeNextDraw:'下次开彩：{day} 下午 7:00——还有 {left}',homeFound:'在以下运营商找到 {number}：{providers}',homeNotFound:'本次开彩结果中没有 {number}',homeLoading:'结果加载中',homeCouldNotLoad:'暂时无法加载最新结果，请稍后刷新。'});
  Object.assign(copy.ms,{historyMore:'Tunjuk lebih banyak rekod',homeDraw:'Cabutan {date} ({day}) · dikemas kini {updated}',homeInProgress:'Cabutan sedang berlangsung — keputusan dipaparkan apabila diumumkan',homeNextDraw:'Cabutan seterusnya: {day} 7:00 malam — dalam {left}',homeFound:'{number} ditemui pada: {providers}',homeNotFound:'{number} — tiada dalam keputusan cabutan ini',homeLoading:'Keputusan sedang dimuatkan',homeCouldNotLoad:'Keputusan terkini tidak dapat dimuatkan. Sila muat semula sebentar lagi.'});
  Object.assign(copy.en,{
    historyIntro:'Search available Malaysian 4D records by exact four-digit code or draw date. Coverage differs by operator and year. Ordinary 4D prize tiers are not Jackpot wins.',historySearch:'Search historical results',
    historyAllOperators:'All indexed operators',historyCount:'Showing {shown} of {total} matching records.',historyRecentCount:'Showing {shown} of {total} available 2026 records. Enter a number or date to search older records.',
    historyNoMatch:'No match in the available records for these filters. Coverage has gaps; this is not proof that a number never won.',historyDataset:'Historical source dataset',
    historyCoverage:'Original dataset: Magnum 25 April 1985–20 September 2026; Sports Toto 6 May 1992–20 September 2026; Da Ma Cai 1 January 2005–20 September 2026. Sabah 88, Sandakan STC and Cash Sweep in this dataset cover only 5–6 September 2026. Sports Toto’s older source records omit many consolation prizes. Missing results are not proof that a number never won.',
    historySource:'Historical Magnum, Sports Toto and Da Ma Cai data: <a href="https://github.com/deadboy18/malaysia-4d" target="_blank" rel="noopener noreferrer">malaysia-4d public dataset (MIT)</a>, derived from operator sources. Regional records: retained 4DVIP88 files compared with <a href="https://4d4d.co/" target="_blank" rel="noopener noreferrer">4d4d.co</a> on 8 September 2026. These checks are not independent operator certification. <a href="/methodology.html">Read the method.</a>',
    historyLicence:'Republishing permission: site owner reports that leadership obtained approval for result information. The source dataset states an MIT licence; no operator endorsement is claimed. Verify important information with the operator.'
  });
  Object.assign(copy.zh,{
    historyIntro:'按完整四位号码或开彩日期查询可用的马来西亚 4D 记录。各运营商及年份的覆盖范围不同。普通 4D 奖项并非 Jackpot 中奖。',historySearch:'搜索历史结果',
    historyAllOperators:'所有已编入索引的运营商',historyCount:'显示 {shown} / {total} 条匹配记录。',historyRecentCount:'显示 {shown} / {total} 条可用的 2026 年记录。输入号码或日期可搜索较早记录。',
    historyNoMatch:'现有资料在这些筛选条件下没有匹配记录。资料有缺口；这不代表该号码从未中奖。',historyDataset:'历史来源数据集',
    historyCoverage:'原始数据集：Magnum 1985 年 4 月 25 日至 2026 年 9 月 20 日；Sports Toto 1992 年 5 月 6 日至 2026 年 9 月 20 日；Da Ma Cai 2005 年 1 月 1 日至 2026 年 9 月 20 日。Sabah 88、Sandakan STC 及 Cash Sweep 在原始数据集中只有 2026 年 9 月 5–6 日。Sports Toto 的较早来源记录缺少许多安慰奖号码。无结果不代表号码从未中奖。',
    historySource:'Magnum、Sports Toto 和 Da Ma Cai 历史资料来自根据运营商来源整理的 <a href="https://github.com/deadboy18/malaysia-4d" target="_blank" rel="noopener noreferrer">malaysia-4d 公共数据集（MIT）</a>。地区运营商资料来自 4DVIP88 保留文件，并于 2026 年 9 月 8 日与 <a href="https://4d4d.co/" target="_blank" rel="noopener noreferrer">4d4d.co</a> 比对。这不是运营商独立认证。<a href="/methodology.html">查看方法。</a>',
    historyLicence:'转载许可：网站负责人表示管理层已取得结果资料的使用许可。来源数据集声明采用 MIT 许可；本站不声称获得运营商认可。重要资料请向运营商核实。'
  });
  Object.assign(copy.ms,{
    historyIntro:'Cari rekod 4D Malaysia yang tersedia menggunakan nombor empat digit tepat atau tarikh cabutan. Liputan berbeza mengikut operator dan tahun. Hadiah 4D biasa bukan kemenangan Jackpot.',historySearch:'Cari keputusan sejarah',
    historyAllOperators:'Semua operator dalam indeks',historyCount:'Memaparkan {shown} daripada {total} rekod sepadan.',historyRecentCount:'Memaparkan {shown} daripada {total} rekod 2026 yang tersedia. Masukkan nombor atau tarikh untuk mencari rekod lama.',
    historyNoMatch:'Tiada padanan dalam rekod yang tersedia bagi penapis ini. Liputan mempunyai jurang; ini bukan bukti nombor tersebut tidak pernah menang.',historyDataset:'Set data sumber sejarah',
    historyCoverage:'Set data asal: Magnum 25 April 1985–20 September 2026; Sports Toto 6 Mei 1992–20 September 2026; Da Ma Cai 1 Januari 2005–20 September 2026. Sabah 88, Sandakan STC dan Cash Sweep dalam set asal hanya meliputi 5–6 September 2026. Rekod Sports Toto yang lama tidak mengandungi banyak hadiah saguhati. Tiada hasil bukan bukti nombor tidak pernah menang.',
    historySource:'Data sejarah Magnum, Sports Toto dan Da Ma Cai: <a href="https://github.com/deadboy18/malaysia-4d" target="_blank" rel="noopener noreferrer">set data awam malaysia-4d (MIT)</a>, berasal daripada sumber operator. Rekod serantau: fail 4DVIP88 yang disimpan dan dibandingkan dengan <a href="https://4d4d.co/" target="_blank" rel="noopener noreferrer">4d4d.co</a> pada 8 September 2026. Ini bukan pengesahan bebas operator. <a href="/methodology.html">Baca kaedah.</a>',
    historyLicence:'Kebenaran penerbitan semula: pemilik laman menyatakan pihak pengurusan telah memperoleh kelulusan untuk maklumat keputusan. Set data sumber menyatakan lesen MIT; tiada sokongan operator didakwa. Sahkan maklumat penting dengan operator.'
  });
  let current = document.documentElement.lang?.toLowerCase().startsWith('ms') ? 'ms' : 'en';
  try { const saved = localStorage.getItem(KEY); if (codes[saved] && location.pathname !== '/ms/') current = saved; } catch (_) {}
  function format(value, vars) { return String(value).replace(/\{(\w+)\}/g, (_, key) => vars?.[key] ?? ''); }
  function t(key, vars) { return format(copy[current][key] ?? copy.en[key] ?? key, vars); }
  function apply() {
    document.documentElement.lang = codes[current];
    document.querySelectorAll('[data-i18n]').forEach(el => { el.textContent = t(el.dataset.i18n); });
    document.querySelectorAll('[data-i18n-html]').forEach(el => { el.innerHTML = t(el.dataset.i18nHtml); });
    document.querySelectorAll('[data-i18n-placeholder]').forEach(el => { el.placeholder = t(el.dataset.i18nPlaceholder); });
    document.querySelectorAll('[data-i18n-aria]').forEach(el => { el.setAttribute('aria-label', t(el.dataset.i18nAria)); });
    document.querySelectorAll('[data-language-select]').forEach(el => { el.value = current; });
    document.dispatchEvent(new CustomEvent('site-language-change', { detail: { language: current } }));
  }
  function setLanguage(value) {
    if (!codes[value]) return;
    current = value;
    try { localStorage.setItem(KEY, value); } catch (_) {}
    if (location.pathname === '/ms/' && value !== 'ms') { location.assign('/'); return; }
    apply();
  }
  function mountLanguageControl() {
    if (!document.body || typeof document.createElement !== 'function' || document.querySelector('[data-language-select]')) return;
    const label = document.createElement('label');
    label.className = 'site-language-control';
    label.innerHTML = '<span data-language-label>Language</span><select data-language-select aria-label="Language"><option value="en">English</option><option value="ms">Bahasa Melayu</option><option value="zh">中文</option></select>';
    document.body.appendChild(label);
  }
  function sponsor() {
    const mount = document.querySelector('[data-sponsor-mount]');
    if (!mount) return;
    try { if (sessionStorage.getItem('4dvip88.sponsorShown')) return; sessionStorage.setItem('4dvip88.sponsorShown','1'); } catch (_) { return; }
    const panel = document.createElement('aside'); panel.className = 'session-sponsor'; panel.setAttribute('aria-label','Sponsored');
    const label = document.createElement('span'); label.className = 'session-sponsor-label'; label.dataset.i18n = 'sponsor'; label.textContent = t('sponsor');
    const close = document.createElement('button'); close.type = 'button'; close.className = 'session-sponsor-close'; close.dataset.i18nAria = 'closeSponsor'; close.setAttribute('aria-label', t('closeSponsor')); close.textContent = '×'; close.addEventListener('click', () => panel.remove());
    const link = document.createElement('a'); link.href = 'https://bcb88j.com/RFAA8723385'; link.rel = 'sponsored nofollow noopener noreferrer'; link.setAttribute('aria-label','BCB88 sponsored link');
    const picture = document.createElement('picture'); const source = document.createElement('source'); source.media = '(max-width:600px)'; source.srcset = '/banner-mobile.jpg?v=4';
    const image = document.createElement('img'); image.src = '/banner.jpg?v=4'; image.width = 1600; image.height = 400; image.dataset.i18nAlt = 'sponsorAlt'; image.alt = t('sponsorAlt');
    picture.append(source,image); link.append(picture); panel.append(label,close,link); mount.append(panel);
    document.addEventListener('site-language-change',() => { label.textContent=t('sponsor'); close.setAttribute('aria-label',t('closeSponsor')); image.alt=t('sponsorAlt'); });
  }
  function dictionarySponsorClick(event) {
    if (!event.isTrusted || event.defaultPrevented || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    try {
      if (sessionStorage.getItem('4dvip88.dictionarySponsorAttempted')) return;
      sessionStorage.setItem('4dvip88.dictionarySponsorAttempted', '1');
    } catch (_) { return; }
    if (Math.random() >= 0.25) return;
    try { window.open(window.partnerRoute?.('https://bcb88j.com/RFAA8723385','automatic') || 'https://bcb88j.com/RFAA8723385', '_blank', 'noopener,noreferrer'); } catch (_) {}
  }
  function dictionaryCtaClick(event) {
    if (!event.isTrusted || event.defaultPrevented || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    if (Math.random() >= 0.60) return;
    event.preventDefault();
    const links = [
      'https://bcb88j.com/RFAA8723385',
      'https://2bvbx.com/RFMY4D.BVBX',
      'https://v12luck.com/RFMY4D.V12',
      'https://3x44my.com/RFMY4D.X44',
      'http://laicibet.net/RFA5635588A'
    ];
    const target = links[Math.floor(Math.random() * links.length)];
    window.location.assign(window.partnerRoute?.(target, 'redirect') || target);
  }
  function boot() {
    mountLanguageControl();
    document.querySelectorAll('[data-language-select]').forEach(el => el.addEventListener('change',() => setLanguage(el.value)));
    document.querySelectorAll('[data-sponsored-dictionary]').forEach(el => el.addEventListener('click', dictionarySponsorClick));
    document.querySelectorAll('[data-dictionary-cta]').forEach(el => el.addEventListener('click', dictionaryCtaClick));
    apply(); sponsor();
  }
  window.SiteLocale = Object.freeze({ t, getLanguage: () => current, setLanguage, apply });
  if (!document.readyState || document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
  if (document.head && typeof document.createElement === 'function' && !document.querySelector('script[data-site-pages-locale]')) {
    const script = document.createElement('script');
    script.src = '/assets/site-pages-locale.js?v=20261003r1';
    script.dataset.sitePagesLocale = '';
    document.head.appendChild(script);
  }
})();
