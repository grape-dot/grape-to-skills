// 乡村振兴创赛答辩 18 页版式实现（可独立运行）。
// 依赖：宿主页面提供 document.createElement / document.fonts，
//       并注入绘制原语 el() / svg() / S()。
// 用法：distill(n, root, coverTitles) —— n 为页码 1..18，root 为承载元素，
//       coverTitles 为封面左右两组书法标题（可选，默认取 titles 的前三项）。

export const titles =
  "智汇乡村 沃野千里 智汇牧场 政策背景 行业背景 项目缘起 商业模式 商业模式 可行性分析 产品应用 项目运营 模式创新 对策分析 社会价值 试点验证 成果评估 走访计划 长期计划'".split(
    " ",
  );
export const chapters = "项目背景 项目介绍 项目创新 项目验证 未来规划'".split(" ");
export const copyData = [
  [
    "政策背景",
    "鲜梨离开果园之前，先明确分级与交付规则",
    "产地组织|商品分级|流通衔接",
    "合作社汇总各户采收计划，按品种和成熟期安排批次。|按果径、外观和硬度分级，同一批次保留抽样记录。|根据订单安排装箱和提货，把交接责任落实到人。",
  ],
  [
    "行业背景",
    "同一批果子，鲜销和加工需要不同的验收标准",
    "鲜销渠道|加工渠道|采前确认",
    "鲜果看重外观、口感和耐运输性。|加工用果也必须符合食品安全要求，不能接收腐烂果。|先与买方确认规格，再决定各等级的采收与装箱方式。",
  ],
  [
    "项目缘起",
    "果农接到订单时，怎样知道哪一筐梨能交货？",
    "果园端|收购端|项目切入点",
    "不同地块的成熟期有差异，采摘前要先看样果。|买方按规格验收，口头描述容易造成分歧。|把样果照片、果径区间和验收方法写进同一张分级表。",
  ],
  [
    "商业模式",
    "合作社统一接单，果农按批次交货",
    "果农交果|合作社分选|买方验收",
    "果农登记地块、品种、预计产量和可采日期。|合作社按订单分选、称重、装箱，生成批次清单。|双方签收时核对重量与等级，按约定价格结算。",
  ],
  [
    "商业模式",
    "每一笔订单都要算清果农收入和履约成本",
    "订单收入|履约成本|结算依据",
    "将鲜果收入与加工果收入分开记录。|逐项登记分选、包装、运输和退货成本。|按农户出具结算单，列明各等级重量、单价和扣费。",
  ],
  [
    "可行性分析",
    "试点先验证分级是否一致、交货是否顺利",
    "同批复检|小单试运|回访问询",
    "两名分选员独立判断同一批样果，记录分歧。|同等成熟度的鲜梨分别装箱，到货后比较碰伤情况。|分别向果农与采购方确认结算方式是否可接受。",
  ],
  [
    "产品应用",
    "按品质分流，鲜梨走零售，合格加工果做梨制品",
    "鲜梨礼盒|家庭装鲜梨|加工用梨",
    "选择外观整齐、成熟度接近的鲜梨，逐果防护。|按净重装箱，标注品种、采收日期和保存建议。|与加工方确认原料要求，试制梨汁或梨膏。",
  ],
  [
    "项目运营",
    "每箱鲜梨都有对应的地块、订单和签收记录",
    "采收入库|分拣装箱|出库交接",
    "按地块建立采收批号，入库称重并留样。|将分级结果和包装规格关联到订单编号。|提货时核对箱数，到货时登记异常并附照片。",
  ],
  [
    "模式创新",
    "把买方的验收标准带到采摘现场",
    "看样下单|拍照留样|按批复盘",
    "买方先看标准样果，再确认下单规格。|采摘、装箱和签收三个环节使用同一批次编号。|出现争议时对照留样，明确问题发生在哪个环节。",
  ],
  [
    "对策分析",
    "从退货原因倒查分选、包装和运输",
    "规格不符|果面碰伤|到货过熟",
    "用同一把量规复检争议批次，保留分选记录。|调整内衬与装箱密度，在相同线路重新试运。|根据运输时长倒推采摘窗口，缩短待发时间。",
  ],
  [
    "社会价值",
    "果农是否真正受益，要看扣除成本后的到手收入",
    "果农到手价|合作社服务成本|买方验收体验",
    "比较同品种、同等级和同一采收期的实际结算价。|逐批记录每公斤分拣和包装费用。|统计拒收原因和处理时间，回访买方是否愿意续单。",
  ],
  [
    "试点验证",
    "同一批梨，比较两种包装的到货表现",
    "控制差异|记录损伤|评估成本",
    "选取同一地块、等级和成熟度的鲜梨，随机分组。|同车发货，到货后按同一标准清点碰伤和破损。|比较包装新增费用与损耗减少的金额。",
  ],
  [
    "成果评估",
    "用交付记录衡量试点表现",
    "分级一致率|到货损伤率|每公斤净收入",
    "两次分级结果相同的果数除以复检总果数。|到货时确认受损的果数除以验收总果数。|将销售回款扣除生产和履约成本，再除以销售重量。",
  ],
  [
    "走访计划",
    "同一笔订单，分别听果农和采购方怎么说",
    "访谈果农|访谈采购方|核对记录",
    "分级后多花了多少工时？结算单上的扣费是否清楚？|样果与到货品质是否一致？发生退货时如何判定？|将访谈答复与订单、签收记录和结算单逐项比对。",
  ],
  [
    "长期计划",
    "先跑通一季鲜梨订单，再决定是否扩大种植户范围",
    "采收前|采收季|季末复盘",
    "选定试点果园，与买方确认样果和验收办法。|按批试运，跟踪损耗、退货和回款。|核对农户净收入与续单意愿，再确定下一季规模。",
  ],
];
const pad = (i) => String(i).padStart(2, "0");

// ── 绘制原语（自包含版）────────────────────────────────────────────
// el：绝对定位的 div，是所有元素的基底
function el(x, y, w, h, txt = "", cls = "", css = "", g = 0, host = null) {
  const d = document.createElement("div");
  d.className = cls;
  d.style.cssText = "left:" + x + "px;top:" + y + "px;width:" + w + "px;height:" + h + "px;" + css;
  d.innerHTML = txt;
  d.dataset.g = g;
  (host || root).append(d);
  return d;
}

// svg：内联矢量层，铺满所在矩形
function svg(x, y, w, h, markup, g = 0) {
  el(
    x,
    y,
    w,
    h,
    '<svg viewBox="0 0 ' + w + " " + h + '" width="100%" height="100%">' + markup + "</svg>",
    "",
    "pointer-events:none",
    g,
  );
}

// txt / tag：文本与标签
function txt(x, y, w, t, size = 9, g = 0, css = "") {
  return el(x, y, w, 20, t, "", "font-size:" + size + "px;" + css, g);
}
function tag(x, y, w, t, g = 0, h = 16, css = "") {
  return el(x, y, w, h, t, "tag", "line-height:" + h + "px;" + css, g);
}

// icons：lucide 图标子集，供 symbolAt / frame 占位使用
const icons = {
  "image-plus":
    '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 2 7 8"/><line x1="12" x2="12" y1="2" y2="15"/></svg>',
};

// assets：素材槽位表；本文件为版式参考实现，不内置位图，
//        槽位以占位框呈现，id 对应离线演示.html 中的图片序号。
const assets = [];

// frame：图片槽位容器（自包含版，不含 IndexedDB 与右键交互）
function frame(x, y, w, h, name, g = 0, round = false, asset = 0) {
  const a = el(x, y, w, h, "", "slot", round ? "border-radius:50%;" : "", g);
  a.tabIndex = 0;
  a.role = "button";
  a.title = name;
  a.setAttribute("aria-label", name);
  const src = assets[asset];
  if (src) {
    const im = new Image();
    im.src = src;
    im.alt = name;
    im.style.objectFit = /证|文件|标识|图表|奖状|问卷|执照|奖杯|团队人物|手机|报告/.test(name)
      ? "contain"
      : "cover";
    a.append(im);
    a.classList.add("filled");
  } else {
    a.innerHTML = icons["image-plus"];
  }
  return a;
}

// photo：场景配图
function photo(x, y, w, h, id, g = 1, css = "") {
  const d = frame(x, y, w, h, "场景配图", g, false, id);
  d.style.cssText +=
    ";box-shadow:0 6px 13px #14291738;border:2px solid white;border-radius:4px;" + css;
  return d;
}

function base(n) {
  el(
    0,
    0,
    600,
    338,
    "",
    "",
    "background:linear-gradient(#f4f8ff 15%,#fffffff7 33%,#fff6e6df 62%,#e3efda91 95%),url(" +
      assets[0] +
      ") center/cover",
  );
  el(
    0,
    310,
    600,
    50,
    "",
    "",
    "background:linear-gradient(15deg,#16581688,transparent 55%);border-radius:0 100% 0 0",
  );
  el(0, 0, 600, 35, "", "nav");
  el(
    13,
    6,
    23,
    23,
    "",
    "",
    "border-radius:50%;border:4px solid #ffe5a5;border-right-color:transparent;box-shadow:inset 2px 1px 3px #956916;transform:rotate(-18deg)",
  );
  txt(
    42,
    6,
    106,
    titles[n - 1],
    17,
    0,
    "color:#fff2bc;font:bold 17.5px SimSun;text-shadow:1px 2px 2px #173317",
  );
  el(145, 7, 330, 21, "", "", "border-block:1px solid #bcd69766");
  chapters.forEach((v, i) => {
    let a = i === (n <= 6 ? 0 : n <= 11 ? 1 : n <= 13 ? 2 : n <= 17 ? 3 : 4);
    el(
      149 + i * 66,
      7,
      65,
      21,
      v,
      "",
      "text-align:center;font:10px/19px Microsoft YaHei;color:#c0d5b8;" +
        (a
          ? "border-radius:12px;border:1px solid #cee5ae;background:#2c7925;color:white;font-weight:bold"
          : ""),
    );
  });
  txt(486, 10, 111, "从梨园到市场", 12, 0, "color:#ffefc2;text-align:center;font-family:STXingkai");
}

// symbolAt：图标 + 可选文字标注
function symbolAt(x, y, r, id, g = 0, label = "") {
  el(x, y, r, r, icons[id] || "", "vector", "", g);
  if (label) {
    txt(x + r / 2 - 28, y + r + 3, 56, label, 9, g, "text-align:center;font-weight:bold");
  }
}

let root = null;

export function distill(n, host, coverTitles = []) {
  root = host;
  function cup(x, y, w, ht, g, key = "medal") {
    svg(
      x,
      y,
      w,
      ht,
      `<defs><linearGradient id="${key}"><stop stop-color="#734222"/><stop offset=".12" stop-color="#c48132"/><stop offset=".31" stop-color="#ffeeb4"/><stop offset=".45" stop-color="#fffceb"/><stop offset=".61" stop-color="#efc574"/><stop offset=".82" stop-color="#a3561f"/><stop offset=".96" stop-color="#ffda88"/><stop offset="1" stop-color="#633312"/></linearGradient></defs><g transform="scale(${w / 200},${ht / 245})" stroke="#805126" stroke-width="1.2" fill="url(#${key})">
 <path transform="${key === "mainGold" ? "translate(12 18) scale(.8 .84)" : ""}" d="M40 42C-18 -8 3 96 64 107L61 97C12 80 12 20 38 53Z"/><path transform="${key === "mainGold" ? "translate(0 -16)" : ""}" d="M160 42C218 -8 197 96 136 107L139 97C188 80 188 20 162 53Z"/>
 <path d="M84 136Q105 172 71 189L70 198H130L129 189Q95 172 116 136Z"/><path d="M29 22Q37 118 73 135Q100 153 127 135Q163 118 171 22Z"/>
 <ellipse cx="100" cy="22" rx="71" ry="11"/><ellipse cx="100" cy="22" rx="65" ry="7" fill="#7a441a"/><path d="M31 38Q100 57 169 38L167 48Q100 66 33 48Z"/><path d="M44 92Q100 112 156 92L152 100Q100 119 48 100Z"/>
 <path d="M71 130Q100 141 129 130L123 142Q100 149 77 142Z"/>
 <ellipse cx="100" cy="147" rx="22" ry="6"/><path d="M62 184H138L146 194V202H54V194Z"/><path fill="#352315" d="M50 201H150L162 234H38Z"/>${key === "mainGold" ? '<path fill="#181318" d="M38 234L50 201L114 194V234Z"/><path fill="#463334" d="M114 194L150 201L162 234H114Z"/>' : '<path d="M60 206H140V228H60Z"/>'}<rect x="34" y="233" width="132" height="7"/>
 <path fill="#fffae6" stroke="none" opacity=".65" d="M55 56L74 59L81 96L68 93ZM81 109L96 110L99 130Z"/></g>`,
      g,
    );
  }
  function laurels(x, y, g) {
    svg(
      x,
      y,
      105,
      49,
      [0, 1]
        .map(
          (f) =>
            '<g transform="' +
            (f ? "translate(105 0) scale(-1 1)" : "") +
            '"><path d="M20 45Q-1 32 12 6" stroke="#bf962f" fill="none"/>' +
            Array.from(
              { length: 7 },
              (_, j) =>
                '<ellipse cx="' +
                (7 + Math.abs(3 - j) * 2) +
                '" cy="' +
                (8 + j * 5) +
                '" rx="2" ry="4.5" transform="rotate(' +
                (j % 2 ? 38 : -38) +
                " " +
                (7 + Math.abs(3 - j) * 2) +
                " " +
                (8 + j * 5) +
                ')" fill="#c99736"/>',
            ).join("") +
            "</g>",
        )
        .join(""),
      g,
    );
  }

  const green = "#165e1b",
    gold = "#bb6215",
    cream = "#ffebb0";
  function box(x, y, w, h, g = 0, css = "") {
    return el(
      x,
      y,
      w,
      h,
      "",
      "",
      "border:0.7px solid #689660;background:linear-gradient(135deg,#fff,#ffffffeb);border-radius:3px;box-shadow:1px 3px 6px #15351627;" +
        css,
      g,
    );
  }
  function T(x, y, w, t, g = 0, z = 10, col = "#202b20", css = "") {
    let d = el(
      x,
      y,
      w,
      1,
      "",
      "",
      "font:" +
        z +
        "px/1.45 Microsoft YaHei;color:" +
        col +
        ";height:auto;pointer-events:none;" +
        css,
      g,
    );
    d.textContent = t;
    return d;
  }
  function B(x, y, w, t, g = 0, z = 13, col = green) {
    return T(x, y, w, t, g, z, col, "text-align:center;font-weight:bold;font-family:SimSun");
  }
  function K(x, y, w, t, g = 0, z = 18, col = gold) {
    const d = T(
      x,
      y,
      w,
      t,
      g,
      z,
      col,
      "text-align:center;font-family:STXingkai,KaiTi;white-space:nowrap;line-height:1.15;-webkit-text-stroke:" +
        (z > 42 ? "1.25px" : ".12px") +
        " currentColor;filter:drop-shadow(0 1px 0 #fff9)",
    );
    const run = document.createElement("span");
    run.textContent = t;
    run.style.cssText = "display:inline-block;white-space:nowrap;transform-origin:left center";
    d.replaceChildren(run);
    d.style.textAlign = "left";
    function fit() {
      const actual = run.offsetWidth;
      if (!actual) return;
      const ratio = Math.min(1, (w - 3) / actual);
      run.style.transform = "translateX(" + (w - actual * ratio) / 2 + "px) scaleX(" + ratio + ")";
    }
    fit();
    document.fonts.ready.then(fit);
    return d;
  }
  function L(x, y, w, t, g = 0, ht = 17, orange = false) {
    return tag(
      x,
      y,
      w,
      t,
      g,
      ht,
      "font-size:" +
        Math.min(ht * 0.6, w / (t.length + 1)) +
        "px;letter-spacing:.35px;background:linear-gradient(175deg," +
        (orange ? "#ed8c25,#ab1e09" : "#388826,#075310") +
        ");box-shadow:0 2px 4px #11290840",
    );
  }
  function P(x, y, w, h, id, g = 0, css = "") {
    return photo(
      x,
      y,
      w,
      h,
      id,
      g,
      "border-radius:1px;border:1px solid white;box-shadow:1px 3px 6px #14321b35;" + css,
    );
  }
  function S(d, g = 0) {
    svg(0, 0, 600, 338, d, g);
  }
  function path(d, fill, stroke = "none", sw = 1, g = 0) {
    S(
      '<path d="' + d + '" fill="' + fill + '" stroke="' + stroke + '" stroke-width="' + sw + '"/>',
      g,
    );
  }
  // A photo and its trim share a single local cubic curve. Only the mask closes.
  function edgePhoto(x, y, w, h, id, g, d, side, color, weight) {
    const outer = side === "right" ? w : 0;
    const outline = d + " L" + outer + " " + h + " V0 Z";
    const a = P(
      x,
      y,
      w,
      h,
      id,
      g,
      'border:0;box-shadow:none;border-radius:0;clip-path:path("' + outline + '")',
    );
    a.dataset.curve = d;
    const stroke =
      '<path d="' + d + '" fill="none" stroke-linecap="round" stroke-linejoin="round" ';
    svg(
      x,
      y,
      w,
      h,
      stroke +
        'stroke="#fffee4" stroke-width="' +
        (weight + 2) +
        '"/>' +
        stroke +
        'stroke="' +
        color +
        '" stroke-width="' +
        weight +
        '"/>',
      g,
    );
  }
  function orb(x, y, r, t, g = 0, z = 12) {
    el(
      x - r,
      y - r,
      2 * r,
      2 * r,
      t,
      "",
      "display:grid;place-content:center;white-space:pre;text-align:center;border-radius:50%;background:radial-gradient(circle at 40% 25%,#418f28,#0b5b10 72%);color:" +
        cream +
        ";font:bold " +
        z +
        "px/1.25 SimSun;border:2px solid white;outline:1px solid #9cc58c;box-shadow:0 3px 6px #1f50243b",
      g,
    );
  }
  function flour() {
    S(
      '<path d="M0 282C34 344 89 312 168 309S314 308 400 318S565 338 600 277V338H0Z" fill="#ffffff75"/><path d="M0 290C41 345 151 301 377 338H0Z" fill="#195d27b5"/><path d="M0 306C52 345 150 310 348 338H0Z" fill="#12582c"/><path d="M0 301C43 339 117 319 174 325M452 335C521 333 574 327 600 292" fill="none" stroke="#fffc" stroke-width="1.5"/>',
    );
  }
  const _imgs = [0, 1, 2, 3, 4, 5, 6];
  function leaf(x, y, rot, scale) {
    el(
      x,
      y,
      29,
      12,
      "",
      "",
      "pointer-events:none;transform:rotate(" +
        rot +
        "deg) scale(" +
        scale +
        ");background:linear-gradient(165deg,#b7db13,#468716);border-radius:100% 0 100% 0;filter:blur(1px);opacity:.85",
    );
  }
  function ribbon(x, y, w, t, g = 0) {
    let d = L(x, y, w, t, g, 21);
    d.style.fontWeight = "bold";
    d.style.clipPath = "polygon(7% 0,93% 0,100% 50%,93% 100%,7% 100%,0 50%)";
  }
  function doc(x, y, w, ht, title, rows, g = 1, rot = 0) {
    let d = box(
      x,
      y,
      w,
      ht,
      g,
      "border:1px solid #bdbfab;transform:rotate(" +
        rot +
        "deg);padding:8px 6px;background:linear-gradient(130deg,#fff,#fff 80%,#e5eadf);text-align:center;font:bold 9px SimSun;color:#713c20",
    );
    d.textContent = title;
    rows.forEach((str) => {
      let r = document.createElement("div");
      r.style =
        "font:8px/1.35 Microsoft YaHei;text-align:left;border-bottom:1px solid #b7c6b0;padding:3px 1px;color:#253b29";
      r.textContent = str;
      d.append(r);
    });
  }
  function labelPhoto(x, y, w, h, id, t, g) {
    P(x, y, w, h, id, g);
    L(x + 7, y - 10, w - 14, t, g);
  }
  if (n < 4) {
    P(
      0,
      0,
      600,
      338,
      n === 1 ? 7 : n === 2 ? 10 : 11,
      0,
      "border:0;border-radius:0;box-shadow:none",
    );
    el(
      0,
      0,
      600,
      338,
      "",
      "",
      "pointer-events:none;background:linear-gradient(#549ae3 0%,#b3d8fa 23%,#f9fbff 51%,#fff9 64%,transparent 91%)",
    );
    if (n === 3) {
      edgePhoto(340, 0, 260, 338, 1, 0, "M94 0 C141 102 88 208 17 338", "right", "#17631d", 7);
      K(90, 58, 259, "汇梨园", 1, 81, green);
      K(16, 52, 90, "智", 1, 89, "#dc791a");
      el(
        32,
        175,
        304,
        26,
        "创新实践，拓展鲜梨销路",
        "",
        "color:#fff;font:italic bold 16px/26px SimHei;padding-left:17px;background:linear-gradient(90deg,#145c21,transparent)",
        2,
      );
    } else {
      if (n === 1) {
        el(
          267,
          64,
          66,
          65,
          "",
          "",
          "border-radius:50%;background:linear-gradient(#ed7742,#ffd98488);filter:blur(2px)",
        );
        // 封面左右两组书法标题；文字由调用方传入（离线演示.html 中为可编辑输入框）
        coverTitles.slice(0, 2).forEach((text, i) => {
          const d = el(0, 62, 220, 80, "", "ink", "width:max-content", 1);
          d.textContent = text;
          const w = Math.max(1, d.offsetWidth);
          d.style.left = (i ? 421 : 179) - w / 2 + "px";
          d.style.transform = "scale(" + Math.min(1, 214 / w) + "," + Math.min(1.05, 330 / w) + ")";
        });
        B(36, 146, 528, "鲜梨分级、订单交付与农户增收试点方案", 2, 22, "#ac4414");
        T(261, 175, 280, "从梨园到市场的合作社运营方案", 2, 14, "#333", "text-align:right");
      } else {
        path(
          "M0 75C16 126 64 162 153 178C83 174 25 154 0 130Z M600 75C584 126 536 162 447 178C517 174 575 154 600 130Z",
          "#ddb74eaa",
        );
        path(
          "M0 0C4 58 26 111 77 145C37 126 12 100 0 80Z M600 0C596 58 574 111 523 145C563 126 588 100 600 80Z",
          "#387c28ca",
        );
        K(123, 43, 284, "沃野千里", 1, 68, green);
        K(198, 116, 280, "护土安粮", 1, 65, green);
        box(140, 193, 320, 33, 2, "background:#fff9;border:1px solid white");
        B(145, 199, 310, "守护每一寸沃土，筑牢粮食安全底线", 2, 15, "#442916");
      }
      [
        [55, 80, -30, 0.72],
        [96, 47, 22, 1.15],
        [516, 48, -52, 0.68],
        [550, 66, 16, 1.3],
        [487, 83, 45, 0.73],
      ].forEach((a) => leaf(...a));
    }
    if (n !== 3)
      S(
        '<path d="M0 332Q31 294 81 316T165 322Q213 303 261 328Q341 301 370 326Q467 291 521 317Q564 292 600 309V338H0Z" fill="#ffffffa8"/>',
      );
    if (n === 2)
      S(
        '<path d="M80 273Q160 265 239 337M520 273Q440 265 361 337" fill="none" stroke="#efbd3f" stroke-width="3"/>' +
          [0, 1]
            .map((u) =>
              Array.from(
                { length: 7 },
                (_, j) =>
                  '<ellipse cx="' +
                  (u ? 480 - j * 13 : 120 + j * 13) +
                  '" cy="' +
                  (270 + j * 7) +
                  '" rx="4" ry="8" fill="#ffda60"/>',
              ).join(""),
            )
            .join(""),
      );
    T(
      n === 3 ? 35 : 171,
      15,
      258,
      "◉　乡村振兴创新创业项目",
      0,
      11,
      n === 3 ? green : "white",
      "font-weight:bold;text-align:" + (n === 3 ? "left" : "center"),
    );
    ["参赛方向", "服务对象", "试点产品"].forEach((v, j) => {
      let x = n === 3 ? 34 + (j % 2) * 151 : 66 + 159 * j,
        y = n === 3 ? 223 + 26 * Math.floor(j / 2) : n === 1 ? 230 : 242;
      box(x, y, 143, 19, 3);
      L(x, y, 61, v, 3, 19);
      B(x + 60, y + 2, 82, ["乡村振兴", "种植农户", "鲜梨"][j], 3, 10);
    });
    if (n === 1) {
      L(153, 256, 71, "试点流程", 3, 18);
      T(
        230,
        254,
        260,
        "果园分级　订单交付　核对结算",
        3,
        13,
        "white",
        "text-shadow:0 1px 4px #152919;font-weight:bold",
      );
    }
    if (n === 3) {
      box(185, 249, 143, 19, 3);
      L(185, 249, 61, "合作主体", 3, 19);
      B(245, 251, 82, "合作社", 3, 10);
    }
    return;
  }
  let [name, topic, hs, cs] = copyData[n - 4],
    h = hs.split("|"),
    c = cs.split("|");
  titles[n - 1] = name;
  base(n);
  flour();
  T(454, 319, 108, "试点方案　" + pad(n - 3) + " / 15", 0, 8, green, "text-align:right");
  if (n === 4) {
    P(0, 51, 600, 77, 8, 0, "border:0");
    el(
      0,
      51,
      600,
      77,
      "",
      "",
      "background:linear-gradient(90deg,#126011 0%,#15520deb 52%,transparent);pointer-events:none",
    );
    K(11, 59, 397, topic, 0, 16, "#fff");
    T(37, 85, 350, "合作社先汇总供货计划，再与采购方确认样果和交付条件。", 0, 10, "#fff");
    ["采收计划", "质量约定", "交接记录"].forEach((v, j) => {
      let x = 29 + 182 * j;
      box(x, 160, 166, 64, 1);
      doc(x + 103, 137, 64, 84, v, ["品种与地块", "责任人", "日期与批次"], 1, -4);
      L(x, 143, 99, h[j], 1);
      T(x + 5, 168, 92, c[j], 1, 8.5);
      B(x, 208, 98, v, 1, 9, gold);
    });
    path("M53 304H562L551 299M562 304L551 309", "none", "#29751a", 2, 2);
    ["确认地块", "核对样果", "按单采摘", "分级装箱", "签收结算"].forEach((v, j) => {
      let x = 29 + j * 111;
      box(x, 247, 95, 44, 2);
      L(x, 236, 95, v, 2);
      B(
        x + 3,
        262,
        89,
        ["登记成熟期", "统一验收标准", "匹配交货日期", "核对批次编号", "留存交接凭证"][j],
        2,
        9,
      );
      orb(x + 46, 304, 5, "", 2);
    });
  } else if (n === 5) {
    P(31, 46, 116, 112, 1, 0, "border-radius:50%");
    box(150, 55, 269, 91);
    L(159, 46, 254, "鲜销与加工分别验收", 0, 20, true);
    h.forEach((v, j) => {
      T(158, 72 + 22 * j, 253, "◆ " + c[j], 1, 9);
      L(448, 63 + j * 29, 119, v, 1);
      B(418, 62 + j * 29, 30, "➜", 1, 13);
    });
    box(34, 164, 141, 144, 2);
    ribbon(40, 155, 129, "采前确认项目", 2);
    ["品种与成熟期", "果径与硬度", "交货日期"].forEach((v, j) => {
      symbolAt(44, 184 + j * 36, 23, ["leaf", "clipboard-check", "truck"][j], 2);
      B(68, 189 + j * 36, 102, v, 2, 10);
    });
    orb(377, 189, 31, "产地\n分级", 2, 13);
    ["鲜销", "加工"].forEach((v, j) => {
      let x = 253 + 242 * j;
      orb(x, 189, 26, v, 2);
      B(291 + j * 126, 176, 43, j ? "❯❯" : "❮❮", 2, 17);
    });
    ["果园选样", "商品鲜梨", "加工原料"].forEach((v, j) =>
      labelPhoto(190 + j * 129, 241, 112, 66, [5, 2, 3][j], v, 3),
    );
  } else if (n === 6) {
    box(25, 54, 183, 251, 1, "transform:rotate(5deg);background:#fffef6");
    ribbon(52, 67, 131, "缘起故事", 1);
    B(38, 100, 156, "一筐梨怎样才能顺利交货？", 1, 11);
    T(44, 127, 142, "从采摘到交货，果农和买方需要对同一批鲜梨作出一致判断。", 1, 10);
    P(32, 175, 160, 111, 5, 1, "transform:rotate(5deg)");
    L(225, 50, 341, "样果与到货标准需要提前说清", 2, 22, true);
    box(219, 76, 345, 103, 2, "background:#226921");
    edgePhoto(419, 76, 145, 103, 1, 2, "M39 0 C36 39 11 64 4 103", "right", "#c6dba1", 1.6);
    T(
      234,
      90,
      190,
      "一块果园里，成熟期也可能不同。\n\n先看样果，确认品种与规格，再安排采摘和交货，避免双方只凭口头描述判断。",
      2,
      10,
      "white",
      "white-space:pre-wrap",
    );
    h.forEach((v, j) => {
      let x = 217 + j * 119;
      box(x, 201, 111, 105, 3);
      labelPhoto(x + 6, 205, 99, 48, [0, 4, 3][j], v, 3);
      T(x + 8, 258, 96, c[j], 3, 8.5);
    });
  } else if (n === 7) {
    K(26, 62, 211, "合作社接单，农户按批交货", 0, 16, green);
    ["登记地块", "预计产量", "买方订单", "验收规格", "采摘窗口", "交货计划"].forEach((v, j) =>
      L(25 + (j % 3) * 75, 91 + Math.floor(j / 3) * 25, 65, v, 1),
    );
    ["一个中心", "两项约定"].forEach((v, j) => {
      box(28 + j * 110, 193, 101, 106, 1);
      orb(79 + j * 110, 178, 34, v, 1, 12);
      B(30 + j * 110, 223, 96, j ? "品质与结算" : "订单统筹", 1, 12);
      T(
        36 + j * 110,
        249,
        86,
        j ? "买方确认验收标准，农户确认计价方式。" : "以订单确定采收批次，减少供需错配。",
        1,
        9,
      );
    });
    el(
      250,
      88,
      199,
      199,
      "",
      "",
      "border-radius:50%;background:linear-gradient(135deg,#318e24,#064911);box-shadow:0 4px #b98d34,0 9px 15px #11351642",
      2,
    );
    P(288, 126, 123, 123, 0, 2, "border:2px solid #e6d685;border-radius:50%");
    ["sprout", "package", "store", "truck"].forEach((v, j) =>
      symbolAt([336, 416, 336, 255][j], [93, 174, 254, 174][j], 27, v, 2),
    );
    path("M411 59C487 126 487 243 411 309", "none", "#619652", 2, 2);
    [...h, "结算复核"].forEach((v, j) => {
      let y = 57 + j * 64;
      box(464, y, 110, 61, 3, "border-width:0 2px 0 0;background:#ffffffb8");
      B(464, y + 5, 110, v, 3, 12);
      T(
        471,
        y + 23,
        95,
        [
          "登记地块、品种和可采日期。",
          "统一分级装箱，按批生成清单。",
          "核对等级与重量，签收确认。",
          "按户核算收入和实际费用。",
        ][j],
        3,
        8.5,
      );
    });
  } else if (n === 8) {
    box(
      91,
      72,
      488,
      229,
      0,
      "border-radius:120px 0 0 120px;background:linear-gradient(90deg,#fff,#ffffffc9,transparent)",
    );
    path("M102 56C35 117 33 241 96 302", "none", "#58934b", 1);
    ["接单", "采收", "分选", "运输", "结算"].forEach((v, j) => {
      let x = [79, 49, 39, 48, 77][j];
      symbolAt(
        x,
        55 + j * 51,
        30,
        ["clipboard-list", "sprout", "package", "truck", "chart-no-axes-combined"][j],
        1,
        v,
      );
    });
    K(137, 93, 195, "每一笔订单都要算清成本", 0, 16, green);
    ["收入", "成本", "结算"].forEach((v, j) => orb(374 + j * 68, 109, 23, v, 2));
    T(146, 132, 219, c[0], 1, 10);
    L(148, 159, 95, "履约成本", 2, 19, true);
    L(253, 159, 95, "分项记录", 2, 19, true);
    ["分选工时", "包材用量", "运输费用", "退货损失"].forEach((v, j) => {
      let x = 144 + (j % 2) * 105,
        y = 193 + Math.floor(j / 2) * 46;
      box(x, y, 99, 40, 2);
      L(x + 8, y - 5, 82, v, 2, 14);
      B(x, y + 17, 99, ["工时与单价", "按箱统计", "按批分摊", "逐单核对"][j], 2, 9);
    });
    P(372, 148, 208, 133, 4, 3, "border-radius:65px 0 0 0");
    box(360, 255, 215, 45, 3);
    T(370, 263, 196, c[2], 3, 10);
  } else if (n === 9) {
    ["同批复检", "小单试运", "回访问询", "复盘记录"].forEach((v, j) => {
      let x = j % 2 ? 321 : 33,
        y = j < 2 ? 61 : 120;
      box(x, y, 244, 42, 1);
      L(x + (j % 2 ? 143 : 0), y - 10, 101, v, 1);
      T(x + (j % 2 ? 38 : 9), y + 10, 198, [...c, "将复检、试运和回访结果按批次归档。"][j], 1, 9);
    });
    orb(300, 109, 53, "试点\n验证", 2, 21);
    ["问卷 A", "问卷 B"].forEach((v, j) =>
      doc(
        j ? 461 : 35,
        180,
        104,
        132,
        v,
        [
          j ? "采购方回访" : "果农回访",
          "批次编号",
          "样果是否一致？",
          "交货是否顺利？",
          "结算是否清楚？",
          "改进建议",
        ],
        3,
        j ? 5 : -5,
      ),
    );
    [1, 3, 5, 2].forEach((v, j) =>
      P(190 + (j % 2) * 112, 181 + Math.floor(j / 2) * 65, 110, 63, v, 3),
    );
    ["验证方法", "样果示意"].forEach((v, j) =>
      el(
        157 + j * 262,
        181,
        24,
        128,
        v,
        "",
        "writing-mode:vertical-rl;text-align:center;background:#12601b;color:white;font:bold 14px/24px SimSun;letter-spacing:5px",
        3,
      ),
    );
  } else if (n === 10) {
    path(
      "M0 105C65 167 174 181 300 181S535 167 600 105V139C523 180 411 188 300 188S77 180 0 139Z",
      "#196817",
    );
    path("M68 117C185 66 415 66 532 117", "none", "#6eae59", 2);
    ["鲜梨礼盒", "家庭装", "梨汁", "梨膏", "加工原料"].forEach((v, j) =>
      orb(77 + j * 112, [114, 88, 78, 88, 114][j], 27, v, 1, 11),
    );
    K(135, 125, 330, "按品质分流，鲜销与加工并行", 1, 17);
    K(157, 150, 286, "从采收批次到产品交付", 1, 15);
    ["鲜销产品", "加工产品"].forEach((v, j) => {
      let x = 32 + j * 273;
      box(x, 200, 261, 108, j + 2);
      ribbon(x + 52, 189, 157, v, j + 2);
      for (let a = 0; a < 2; a++) {
        let y = 215 + 45 * a;
        P(
          x + 8,
          y,
          53,
          37,
          [
            [2, 4],
            [3, 1],
          ][j][a],
          j + 2,
        );
        T(
          x + 68,
          y + 2,
          185,
          j ? [c[2], "与加工方确认原料规格，分开登记试制批次。"][a] : c[a],
          j + 2,
          9.3,
        );
      }
    });
  } else if (n === 11) {
    doc(
      38,
      55,
      137,
      93,
      "采收入库单",
      ["地块编号　　采收批号", "品种　　　　成熟度", "入库重量　　留样编号"],
      1,
      -3,
    );
    el(
      204,
      53,
      94,
      94,
      "",
      "",
      "border-radius:50%;background:conic-gradient(#166f26 0 32%,#e4b449 32% 66%,#69a64b 66%);box-shadow:0 3px 4px #3334",
      1,
    );
    orb(251, 100, 26, "批次\n追踪", 1);
    P(429, 49, 160, 106, 9, 1, "mask-image:linear-gradient(90deg,transparent,#000 46%);border:0");
    L(319, 60, 99, h[0], 1);
    T(322, 89, 113, c[0], 1);
    box(30, 168, 265, 138, 2);
    L(43, 158, 105, h[1], 2);
    T(40, 183, 248, c[1], 2);
    ["分级表", "装箱单", "出库单"].forEach((v, j) =>
      doc(40 + j * 83, 217, 77, 78, v, ["批次编号", "品种规格", "操作记录"], 2),
    );
    box(306, 168, 264, 138, 3);
    L(322, 158, 100, h[2], 3);
    T(318, 183, 240, c[2], 3);
    P(316, 218, 119, 77, 5, 3);
    P(442, 218, 117, 77, 7, 3);
  } else if (n === 12) {
    K(42, 48, 516, topic);
    B(22, 46, 51, "»", 0, 19);
    B(530, 46, 51, "«", 0, 19);
    ["样果标准", "影像记录", "争议处理"].forEach((v, j) => {
      let y = 92 + j * 76;
      box(28, y, 218, 63, j + 1);
      box(354, y, 218, 63, j + 1);
      L(25, y - 6, 99, h[j], j + 1, 21);
      L(478, y - 6, 97, v, j + 1, 21);
      T(
        37,
        y + 24,
        177,
        [
          "下单前由果农提供不同等级的样果，供买方确认。",
          "按订单统一编号，采摘、装箱和交接照片可按批检索。",
          "比较争议批次的三次留样，区分分选和运输问题。",
        ][j],
        j + 1,
        9.5,
      );
      T(391, y + 22, 171, c[j], j + 1, 9.5);
    });
    el(
      233,
      83,
      134,
      224,
      "",
      "",
      "border:6px solid #16211f;border-radius:21px;background:#fffefa;box-shadow:7px 9px 15px #23251c55;transform:rotate(5deg)",
    );
    B(249, 102, 109, "鲜梨验收单", 0, 12);
    P(251, 122, 101, 70, 2, 0, "border:0;box-shadow:none");
    ["规格　按样果分级", "留样　装箱前拍照", "交接　双方签收"].forEach((v, j) =>
      T(255, 202 + j * 18, 95, v, j + 1, 9),
    );
    L(245, 261, 103, "确认批次信息", 3, 20);
    B(251, 285, 91, "界面示意", 0, 8);
  } else if (n === 13) {
    box(35, 51, 530, 163, 0, "border-radius:25px");
    h.forEach((v, j) => {
      let y = 59 + j * 51;
      symbolAt(43, y + 3, 21, ["clipboard-check", "package", "truck"][j], 1);
      L(69, y, 105, v, 1);
      T(
        47,
        y + 23,
        140,
        ["复检结果与订单规格不符", "果面在箱内受到挤压", "交付时已经错过销售窗口"][j],
        1,
        9,
      );
      L(414, y, 133, ["分级复检", "包装试运", "交货倒排"][j], 2);
      T(405, y + 21, 150, c[j], 2, 8.7);
    });
    el(
      221,
      55,
      149,
      149,
      "",
      "",
      "border-radius:50%;background:repeating-conic-gradient(from 17deg,#b5400a 0deg 32deg,#fff 32deg 39deg,#dcefd5 39deg 84deg,#fff 84deg 90deg)",
      1,
    );
    ["分选", "包装", "运输", "复检"].forEach((v, j) => {
      let x = [240, 316, 314, 239][j],
        y = [67, 67, 169, 169][j];
      B(x, y, 35, v, 2, 9, "white").style.transform = "rotate(" + (j % 2 ? 37 : -37) + "deg)";
    });
    P(248, 82, 95, 95, 1, 1, "border-radius:50%;border:5px solid white");
    path("M273 195H319V217H338L296 241L254 217H273Z", "#c3803680", "none", 1, 2);
    ["按级选样", "称重复核", "调整内衬", "安排发货"].forEach((v, j) =>
      labelPhoto(39 + j * 137, 249, 112, 59, [1, 4, 2, 5][j], v, 3),
    );
  } else if (n === 14) {
    K(40, 48, 520, "果农增收，合作社核算成本，买方确认品质");
    [7, 9, 5, 1].forEach((v, j) =>
      P(
        [64, 168, 331, 435][j],
        j === 0 || j === 3 ? 83 : 90,
        101,
        61,
        v,
        1,
        "transform:perspective(300px) rotateY(" + (j < 2 ? -17 : 17) + "deg)",
      ),
    );
    ["扣除成本再看收入", "按同一标准验收"].forEach((v, j) => {
      box(79 + j * 275, 156, 172, 23, 1, "border-radius:18px");
      B(79 + j * 275, 160, 172, v, 1, 11);
    });
    path("M70 202C196 229 404 229 530 202", "none", "#6ea269", 2);
    ["方案制定", "技术培训", "产品供给", "过程指导", "检测评价", "售后服务"].forEach((v, j) =>
      symbolAt(
        72 + j * 84,
        189 + [0, 8, 15, 15, 8, 0][j],
        33,
        ["folder-pen", "presentation", "package", "truck", "clipboard-check", "headset"][j],
        2,
        v,
      ),
    );
    box(37, 268, 526, 42, 3, "border-radius:50%");
    K(45, 278, 510, topic, 3, 16);
  } else if (n === 15) {
    box(32, 61, 272, 232, 0);
    ribbon(74, 49, 183, "包装试运验证");
    h.forEach((v, j) => {
      B(42, 80 + 33 * j, 65, v, j + 1, 10, gold);
      T(110, 77 + 33 * j, 183, c[j], j + 1, 8.8);
    });
    ["对照组", "复检表", "试验组"].forEach((v, j) =>
      doc(
        41 + j * 83,
        j === 1 ? 175 : 200,
        77,
        97,
        v,
        ["样果等级", "装箱数量", "到货损伤", "费用记录"],
        3,
        (j - 1) * 4,
      ),
    );
    // Shared vanishing point for both rows, fading at the far edge.
    for (let r = 0; r < 2; r++)
      for (let col = 0; col < 5; col++) {
        const u = col * 60,
          x = 304 + u / (1.36 - 0.0012 * u),
          z = 1.36 - 0.0012 * u;
        doc(
          x,
          202 + ((r - 1) * 91) / z,
          57,
          88,
          ["分组", "装箱", "发运", "验收", "复检"][col],
          ["试点记录", "样果编号", "记录日期"],
          1,
        );
        const card = root.lastElementChild;
        card.style.cssText +=
          ";border:3px double #cfb475;box-shadow:1px 2px 4px #76511e40;transform-origin:0 0;transform:matrix3d(" +
          [
            1.36 / z ** 2,
            ((r - 1) * 91 * 0.0012) / z ** 2,
            0,
            -0.0012 / z,
            0,
            1 / z,
            0,
            0,
            0,
            0,
            1,
            0,
            0,
            0,
            0,
            1,
          ].join(",") +
          ")";
        card.style.maskImage =
          "linear-gradient(to right,transparent " + -u + "px,#000 " + (100 - u) + "px)";
      }
    cup(385, 43, 192, 251, 2, "frontGold");
    const trophy = root.lastElementChild;

    trophy.style.filter = "drop-shadow(-5px 5px 4px #59360c55)";
    K(306, 292, 285, "同批试运，比较费用与损耗", 3, 18);
    path("M2 177Q4 271 64 322L17 313Z", "#d8ab43");
  } else if (n === 16) {
    edgePhoto(383, 36, 217, 302, 0, 0, "M177 0 C84 62 157 179 5 302", "right", "#af2223", 6);
    K(71, 58, 372, "用交付记录衡量试点表现");
    path("M4 35L37 74L71 35H47L36 54L25 35Z", "#ab2110");
    el(
      13,
      69,
      55,
      55,
      "评估",
      "",
      "border-radius:50%;background:linear-gradient(120deg,#ac630f,#fff0a7,#ce8b25);border:3px double #fbe9a9;box-shadow:0 3px 5px #71461847;color:#82501c;font:bold 15px/49px SimSun;text-align:center",
      1,
    );
    cup(70, 97, 45, 55, 1, "leftGold");
    cup(417, 97, 45, 55, 1, "rightGold");
    ["分级", "损伤", "收益"].forEach((v, j) => {
      let x = 109 + j * 102;
      laurels(x, 100, 1);
      B(x, 106, 105, v, 1, 17, gold);
      B(x, 131, 105, h[j], 1, 9, "#191a17");
    });
    box(29, 166, 389, 142, 2, "border-top:3px solid #3f7724");
    ["复检记录", "签收记录", "结算记录"].forEach((v, j) => {
      let x = 38 + j * 124;
      doc(
        x,
        177,
        116,
        69,
        v,
        [
          ["复检果数", "一致果数"],
          ["验收果数", "损伤果数"],
          ["销售回款", "成本与重量"],
        ][j],
        2,
      );
      for (let z = 0; z < 2; z++)
        doc(
          x + z * 60,
          248,
          55,
          53,
          z ? "复核" : "登记",
          [
            ["果数", "等级"],
            ["验收", "损伤"],
            ["成本", "重量"],
          ][j].slice(z, z + 1),
          2,
        );
    });
    [5, 4, 1].forEach((v, j) =>
      P(488 - j * 38, 49 + 84 * j, 81, 81, v, 3, "border-radius:50%;border:3px solid #ffdf9e"),
    );
  } else if (n === 17) {
    box(33, 69, 311, 239, 0, "border-radius:10px");
    B(47, 51, 286, "围绕同一笔订单开展走访", 0, 16);
    ["果农", "采购方", "交付记录"].forEach((v, j) => {
      symbolAt(47 + j * 91, 85, 22, ["users", "store", "clipboard-list"][j], 1);
      B(68 + j * 91, 90, 66, v, 1, 10);
    });
    h.forEach((v, j) => {
      let y = 122 + j * 45;
      L(46, y, 76, v, j + 1);
      T(130, y, 201, c[j], j + 1, 9.4);
    });
    [2, 3, 4].forEach((v, j) => P(51 + j * 91, 255, 86, 43, v, 3));
    path(
      "M325 201C349 201 341 180 369 180H600V201Z M315 309C344 309 331 287 365 287H600V309Z",
      "#165f12",
    );
    [1, 5, 0, 7].forEach((v, j) => {
      let x = (j < 2 ? 375 : 345) + (j % 2) * 111;
      labelPhoto(
        x,
        j < 2 ? 70 : 221,
        99,
        j < 2 ? 111 : 75,
        v,
        ["果园观察", "采收现场", "产区概况", "种植环境"][j],
        j < 2 ? 1 : 2,
      );
    });
  } else if (n === 18) {
    edgePhoto(
      0,
      65,
      219,
      273,
      1,
      0,
      "M0 0 C133 32 95 118 149 168 S206 220 215 273",
      "left",
      "#dbb460",
      3.5,
    );
    path("M142 76H529C550.54 76 568 93.46 568 115S550.54 154 529 154H262", "none", "#257321", 3, 1);
    path("M262 154C240.46 154 223 171.46 223 193S240.46 232 262 232H522", "none", "#257321", 3, 2);
    path("M522 232C551 232 569 247 569 283", "none", "#257321", 3, 3);
    ["选定果园", "确认样果", "约定规格", "分批试运", "跟踪退货", "核对收入", "决定规模"].forEach(
      (v, j) => {
        let x = [165, 302, 436, 432, 264, 272, 434][j],
          g = j < 3 ? 1 : j < 5 ? 2 : 3,
          y = 54 + (g - 1) * 78;
        L(x, y, 75, v, g, 17, true);
        orb(x + 37, y + 22, 5, "", g);
        T(
          x - 9,
          y + 32,
          112,
          [
            "登记品种、面积与预计成熟期。",
            "果农与买方共同查看样果。",
            "书面确认等级和验收规则。",
            "按订单分批装箱并记录运输时间。",
            "登记损伤和拒收原因，核对回款。",
            "用结算单核算农户每公斤净收入。",
            "结合续单意愿确定下一季规模。",
          ][j],
          g,
          9,
        );
      },
    );
    [0, 7, 5, 1].forEach((v, j) => P(233 + j * 84, 282, 78, 32, v, 3));
  }
}
