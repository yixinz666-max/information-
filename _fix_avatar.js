const fs = require("fs");
let js = fs.readFileSync("js/main.js", "utf8");

const oldFn = `function generateAvatar(name, size = 64) {
  // 基于姓名生成稳定的颜色
  let hash = 0;
  for (let i = 0; i < name.length; i++) {
    hash = name.charCodeAt(i) + ((hash << 5) - hash);
  }
  const hue = Math.abs(hash % 360);
  const sat = 35 + (hash % 25); // 35-60% saturation (沉稳不刺眼)
  const light = 38 + (hash % 12); // 38-50% lightness (深色背景)
  const bgColor = 'hsl(' + hue + ', ' + sat + '%, ' + light + '%)';
  const textColor = '#ffffff';
  const initial = name.charAt(0);

  const svg = '<svg xmlns="http://www.w3.org/2000/svg" width="' + size + '" height="' + size + '" viewBox="0 0 ' + size + ' ' + size + '">' +
    '<circle cx="' + (size/2) + '" cy="' + (size/2) + '" r="' + (size/2) + '" fill="' + bgColor + '"/>' +
    '<text x="' + (size/2) + '" y="' + (size/2) + '" dy=".1em" text-anchor="middle" fill="' + textColor +
    '" font-family="' + encodeURIComponent('Microsoft YaHei, PingFang SC, sans-serif') +
    '" font-size="' + (size * 0.46) + 'px" font-weight="600">' + initial + '</text>' +
    '</svg>';

  return 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(svg)));
}`;

const newFn = `function generateAvatar(name, size = 64) {
  // 基于姓名生成稳定的柔和配色
  let hash = 0;
  for (let i = 0; i < name.length; i++) {
    hash = name.charCodeAt(i) + ((hash << 5) - hash);
  }
  const hue = Math.abs(hash % 360);
  // 柔和饱和度 + 偏亮的背景
  const sat1 = 20 + (hash % 15);
  const light1 = 70 + (hash % 15);
  const sat2 = 25 + (hash % 12);
  const light2 = 58 + (hash % 12);
  const bgColor1 = 'hsl(' + hue + ', ' + sat1 + '%, ' + light1 + '%)';
  const bgColor2 = 'hsl(' + (hue + 15) + ', ' + sat2 + '%, ' + light2 + '%)';
  const iconColor = 'hsl(' + hue + ', ' + (sat2 + 10) + '%, ' + (light2 - 25) + '%)';
  const initial = name.charAt(0);

  // 简约人物头像：渐变圆形背景 + 人物剪影
  const half = size / 2;
  const headR = size * 0.14;
  const bodyW = size * 0.28;
  const svg = '<svg xmlns="http://www.w3.org/2000/svg" width="' + size + '" height="' + size + '" viewBox="0 0 ' + size + ' ' + size + '">' +
    '<defs><linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">' +
    '<stop offset="0%" stop-color="' + bgColor1 + '"/>' +
    '<stop offset="100%" stop-color="' + bgColor2 + '"/>' +
    '</linearGradient></defs>' +
    '<circle cx="' + half + '" cy="' + half + '" r="' + half + '" fill="url(#bg)"/>' +
    // 人物剪影：头部 + 身体
    '<ellipse cx="' + half + '" cy="' + (half - headR * 0.8) + '" rx="' + headR + '" ry="' + (headR * 1.1) + '" fill="' + iconColor + '" opacity="0.55"/>' +
    '<ellipse cx="' + half + '" cy="' + (half + bodyW * 0.65) + '" rx="' + (bodyW * 0.85) + '" ry="' + (bodyW * 0.9) + '" fill="' + iconColor + '" opacity="0.4"/>' +
    // 姓名首字小标
    '<text x="' + half + '" y="' + (half + size * 0.32) + '" text-anchor="middle" fill="' + iconColor +
    '" font-family="' + encodeURIComponent('PingFang SC, Microsoft YaHei, sans-serif') +
    '" font-size="' + (size * 0.22) + 'px" font-weight="600" opacity="0.65">' + initial + '</text>' +
    '</svg>';

  return 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(svg)));
}`;

js = js.replace(oldFn, newFn);
fs.writeFileSync("js/main.js", js);

// Verify syntax
try {
  new Function(js);
  console.log("JS syntax OK");
} catch(e) {
  console.log("ERROR:", e.message);
}
