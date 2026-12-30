// Office files keep the whole picture and store the crop as separate numbers (srcRect).
async function findCrops(file) {
  const zip = await JSZip.loadAsync(file);
  const parse = async path => new DOMParser().parseFromString(await zip.file(path).async('string'), 'application/xml');
  const parts = Object.keys(zip.files).filter(p => /^(word|ppt|xl)\/.*\.xml$/.test(p));
  const results = [];
  for (const part of parts) {
    const rects = (await parse(part)).getElementsByTagNameNS('*', 'srcRect');
    if (!rects.length) continue;
    const slash = part.lastIndexOf('/');
    const relsPath = `${part.slice(0, slash)}/_rels/${part.slice(slash + 1)}.rels`;
    if (!zip.file(relsPath)) continue;
    const targets = {};
    for (const r of (await parse(relsPath)).getElementsByTagName('Relationship'))
      if (r.getAttribute('TargetMode') !== 'External')
        targets[r.getAttribute('Id')] = new URL(r.getAttribute('Target'), 'http://z/' + part).pathname.slice(1);
    for (const rect of rects) {
      // Values are in thousandths of a percent. Negative values add padding, so ignore those.
      const [l, t, r, b] = ['l', 't', 'r', 'b'].map(k => Math.max(0, Number(rect.getAttribute(k) || 0) / 100000));
      if (!(l || t || r || b)) continue;
      const blip = rect.parentNode.getElementsByTagNameNS('*', 'blip')[0];
      const id = blip && blip.getAttributeNS('http://schemas.openxmlformats.org/officeDocument/2006/relationships', 'embed');
      const media = targets[id] && zip.file(decodeURIComponent(targets[id]));
      if (!media) continue;
      const ext = media.name.split('.').pop().toLowerCase();
      const type = { png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', gif: 'image/gif', bmp: 'image/bmp' }[ext];
      const blob = new Blob([await media.async('uint8array')], { type: type || 'application/octet-stream' });
      results.push({ part, name: media.name.split('/').pop(), blob, previewable: !!type, l, t, r, b });
    }
  }
  return results;
}
