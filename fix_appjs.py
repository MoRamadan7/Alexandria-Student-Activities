#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Patch app.js with new report controls: sub-font, alignment, header color, word sig space"""

with open('dist/app.js', encoding='utf-8') as f:
    js = f.read()

# ==============================================================================
# 1. Add new state variables after currentLogoSize
# ==============================================================================
OLD_LOGO_VAR = "let currentLogoSize = 58; // px"
NEW_LOGO_VAR = """let currentLogoSize = 58; // px
let currentSubFontSize = 11; // px - font for the two header text lines
let currentHeaderTextAlign = 'right'; // alignment for rep-header-line divs
let currentTableHeaderColor = '#073b67'; // header bg color"""

if OLD_LOGO_VAR in js:
    js = js.replace(OLD_LOGO_VAR, NEW_LOGO_VAR)
    print("State vars: added OK")
else:
    print("ERROR: OLD_LOGO_VAR not found!")

# ==============================================================================
# 2. Add wiring for new controls inside initReportPage() after logo steppers
# ==============================================================================
OLD_LOGO_WIRE_END = """  if (btnDecLogo) {
    btnDecLogo.onclick = () => {
      if (currentLogoSize > 40) {
        currentLogoSize -= 4;
        applyLogoSize();
      }
    };
  }

  if (resetBtn) {"""

NEW_LOGO_WIRE_END = """  if (btnDecLogo) {
    btnDecLogo.onclick = () => {
      if (currentLogoSize > 40) {
        currentLogoSize -= 4;
        applyLogoSize();
      }
    };
  }

  // Sub-Font Size Steppers (نص الهيدر تحت لوجو الجامعة)
  const btnIncSubFont = $('#btnIncSubFont');
  const btnDecSubFont = $('#btnDecSubFont');
  if (btnIncSubFont) {
    btnIncSubFont.onclick = () => {
      if (currentSubFontSize < 18) {
        currentSubFontSize += 1;
        applySubFontSize();
      }
    };
  }
  if (btnDecSubFont) {
    btnDecSubFont.onclick = () => {
      if (currentSubFontSize > 8) {
        currentSubFontSize -= 1;
        applySubFontSize();
      }
    };
  }

  // Header text alignment buttons
  const btnAlignRight = $('#btnAlignRight');
  const btnAlignCenter = $('#btnAlignCenter');
  const btnAlignLeft = $('#btnAlignLeft');
  function setHeaderAlign(align) {
    currentHeaderTextAlign = align;
    ['repLine1', 'repLine2'].forEach(id => {
      const el = $('#' + id);
      if (el) el.style.textAlign = align;
    });
    // highlight active button
    [btnAlignRight, btnAlignCenter, btnAlignLeft].forEach(b => { if (b) b.classList.remove('active'); });
    const activeBtn = align === 'right' ? btnAlignRight : align === 'center' ? btnAlignCenter : btnAlignLeft;
    if (activeBtn) activeBtn.classList.add('active');
  }
  if (btnAlignRight) btnAlignRight.onclick = () => setHeaderAlign('right');
  if (btnAlignCenter) btnAlignCenter.onclick = () => setHeaderAlign('center');
  if (btnAlignLeft) btnAlignLeft.onclick = () => setHeaderAlign('left');
  // Apply default
  setHeaderAlign('right');

  // Table header color picker
  const headerColorPicker = $('#repTableHeaderColor');
  if (headerColorPicker) {
    headerColorPicker.oninput = () => {
      currentTableHeaderColor = headerColorPicker.value;
      applyTableHeaderColor();
    };
  }

  if (resetBtn) {"""

if OLD_LOGO_WIRE_END in js:
    js = js.replace(OLD_LOGO_WIRE_END, NEW_LOGO_WIRE_END)
    print("Control wiring: added OK")
else:
    print("ERROR: OLD_LOGO_WIRE_END not found!")

# ==============================================================================
# 3. Add applySubFontSize() and applyTableHeaderColor() functions after applyLogoSize()
# ==============================================================================
OLD_AFTER_LOGO = """function applyLogoSize() {
  const uni = $('#repUniLogo');
  const union = $('#repUnionLogo');"""

# Find where applyLogoSize ends (look for closing })
# Instead patch after the whole applyLogoSize block
# Find the function and its closing brace
idx = js.find('function applyLogoSize()')
if idx >= 0:
    # find the closing } of applyLogoSize
    brace_count = 0
    end_idx = idx
    in_func = False
    for i, ch in enumerate(js[idx:], start=idx):
        if ch == '{':
            brace_count += 1
            in_func = True
        elif ch == '}':
            brace_count -= 1
            if in_func and brace_count == 0:
                end_idx = i + 1
                break
    # Insert new functions after applyLogoSize
    INSERT_AFTER = js[end_idx:end_idx+1]
    NEW_FUNCTIONS = """

function applySubFontSize() {
  ['repLine1', 'repLine2'].forEach(id => {
    const el = $('#' + id);
    if (el) el.style.fontSize = currentSubFontSize + 'px';
  });
  const val = $('#valSubFontSize');
  if (val) val.innerText = currentSubFontSize + 'px';
}

function applyTableHeaderColor() {
  $$('.rep-table th').forEach(th => { th.style.background = currentTableHeaderColor; });
}
"""
    js = js[:end_idx] + NEW_FUNCTIONS + js[end_idx:]
    print("New functions: injected OK")
else:
    print("ERROR: applyLogoSize() not found!")

# ==============================================================================
# 4. Reset sub-font + align + color in resetReportData()
# ==============================================================================
OLD_RESET_SIZES = """  currentTableFontSize = 11;
  currentLogoSize = 58;
  applyTableFontSize();
  applyLogoSize();"""

NEW_RESET_SIZES = """  currentTableFontSize = 11;
  currentLogoSize = 58;
  currentSubFontSize = 11;
  currentHeaderTextAlign = 'right';
  currentTableHeaderColor = '#073b67';
  applyTableFontSize();
  applyLogoSize();
  applySubFontSize();
  applyTableHeaderColor();
  // Reset header lines text
  const repLine1 = $('#repLine1'); if (repLine1) { repLine1.innerText = 'الإدارة العامة لرعاية الشباب'; repLine1.style.textAlign = 'right'; }
  const repLine2 = $('#repLine2'); if (repLine2) { repLine2.innerText = 'اتحاد طلاب الجامعة'; repLine2.style.textAlign = 'right'; }
  const hcp = $('#repTableHeaderColor'); if (hcp) hcp.value = '#073b67';"""

if OLD_RESET_SIZES in js:
    js = js.replace(OLD_RESET_SIZES, NEW_RESET_SIZES)
    print("Reset function: updated OK")
else:
    print("ERROR: OLD_RESET_SIZES not found!")

# ==============================================================================
# 5. Add line1/line2/subFontSize/headerTextAlign/headerColor to exportReportToWord()
# ==============================================================================
OLD_EXPORT_DATA = """    logoSize: currentLogoSize,
    fontSize: currentTableFontSize"""

NEW_EXPORT_DATA = """    logoSize: currentLogoSize,
    fontSize: currentTableFontSize,
    line1: ($('#repLine1') || {}).innerText || 'الإدارة العامة لرعاية الشباب',
    line2: ($('#repLine2') || {}).innerText || 'اتحاد طلاب الجامعة',
    subFontSize: currentSubFontSize,
    headerTextAlign: currentHeaderTextAlign,
    tableHeaderColor: currentTableHeaderColor"""

if OLD_EXPORT_DATA in js:
    js = js.replace(OLD_EXPORT_DATA, NEW_EXPORT_DATA)
    print("Export data: updated OK")
else:
    print("ERROR: OLD_EXPORT_DATA not found!")

# ==============================================================================
# 6. Update buildEventReportWordDocHTML() to use the new data for Word doc header
# ==============================================================================
# Find and update the Word doc header section in buildEventReportWordDocHTML
# to place uni logo + text on RIGHT, union logo on LEFT
# and use dynamic line1/line2 text, subFontSize, headerTextAlign, tableHeaderColor

# First find the word export function
idx_word = js.find('function buildEventReportWordDocHTML(')
if idx_word < 0:
    idx_word = js.find('buildEventReportWordDocHTML')
    print(f"  buildEventReportWordDocHTML found at char: {idx_word}")
else:
    print(f"  buildEventReportWordDocHTML function at char: {idx_word}")

# Find the header table in that function - look for the right/left logo placeholders
# Try to update the th color using d.tableHeaderColor
OLD_WORD_TH_COLOR = "background:#073b67;color:#fff"
NEW_WORD_TH_COLOR = "background:${d.tableHeaderColor||'#073b67'};color:#fff"
count = js.count(OLD_WORD_TH_COLOR)
if count > 0:
    # Only replace occurrences within the word export function - find function range
    func_end = idx_word
    brace_count = 0
    in_func = False
    for i, ch in enumerate(js[idx_word:], start=idx_word):
        if ch == '{':
            brace_count += 1
            in_func = True
        elif ch == '}':
            brace_count -= 1
            if in_func and brace_count == 0:
                func_end = i + 1
                break
    func_body = js[idx_word:func_end]
    new_func_body = func_body.replace(OLD_WORD_TH_COLOR, NEW_WORD_TH_COLOR)
    js = js[:idx_word] + new_func_body + js[func_end:]
    print(f"  Word TH color: replaced {count} occurrence(s) OK")
else:
    print(f"  WARN: OLD_WORD_TH_COLOR not found")

# ==============================================================================
# 7. Add also the applySubFontSize() call to initReportPage at the end
# ==============================================================================
OLD_INIT_END = """  applyTableFontSize();
  applyLogoSize();
}"""

NEW_INIT_END = """  applyTableFontSize();
  applyLogoSize();
  applySubFontSize();
  applyTableHeaderColor();
}"""

if OLD_INIT_END in js:
    js = js.replace(OLD_INIT_END, NEW_INIT_END, 1)  # only first occurrence (initReportPage)
    print("initReportPage end: updated OK")
else:
    print("ERROR: OLD_INIT_END not found!")

with open('dist/app.js', 'w', encoding='utf-8') as f:
    f.write(js)
print("\napp.js patch 2: written OK")
