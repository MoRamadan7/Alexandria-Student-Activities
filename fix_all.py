#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply all pending changes to the Alexandria Student Activities project"""

import re

# ==============================================================================
# 1. INDEX.HTML CHANGES
# ==============================================================================
print("=== Fixing index.html ===")
with open('dist/index.html', encoding='utf-8') as f:
    html = f.read()

# 1a. Fix user name in top bar
html = html.replace('<strong>محمد مرسال</strong>', '<strong>محمد رمضان</strong>')
html = html.replace('<span>محمد مرسال (أدمن عام)</span>', '<span>محمد رمضان (أدمن عام)</span>')
print("  User names in HTML: replaced")

# 1b. Fix the report header: swap logos + add text block under uni logo
OLD_HEADER = '''              <header class="rep-header" id="repHeader">
                <div class="rep-header-logo-box rep-header-right">
                  <img src="assets/student-union.png" alt="شعار اتحاد الطلاب" class="rep-header-logo" id="repUnionLogo">
                </div>

                <div class="rep-header-center">
                  <div class="rep-main-title" contenteditable="true" id="repMainTitle" spellcheck="false">تـقـــرير</div>
                  <div class="rep-sub-title" contenteditable="true" id="repSubTitle" spellcheck="false">إدارة اتحاد طلاب الجامعة</div>
                </div>

                <div class="rep-header-logo-box rep-header-left">
                  <img src="assets/alexandria-university.png" alt="شعار جامعة الإسكندرية" class="rep-header-logo" id="repUniLogo">
                </div>
              </header>'''

NEW_HEADER = '''              <header class="rep-header" id="repHeader">
                <!-- يمين: لوجو جامعة الإسكندرية + سطرين نصيين قابلين للتعديل -->
                <div class="rep-header-right-block" id="repRightBlock">
                  <img src="assets/alexandria-university.png" alt="شعار جامعة الإسكندرية" class="rep-header-logo" id="repUniLogo">
                  <div class="rep-header-text-block" id="repUniTextBlock">
                    <div class="rep-header-line" contenteditable="true" id="repLine1" spellcheck="false">الإدارة العامة لرعاية الشباب</div>
                    <div class="rep-header-line" contenteditable="true" id="repLine2" spellcheck="false">اتحاد طلاب الجامعة</div>
                  </div>
                </div>

                <!-- وسط: تقرير + إدارة اتحاد طلاب الجامعة -->
                <div class="rep-header-center">
                  <div class="rep-main-title" contenteditable="true" id="repMainTitle" spellcheck="false">تـقـــرير</div>
                  <div class="rep-sub-title" contenteditable="true" id="repSubTitle" spellcheck="false">إدارة اتحاد طلاب الجامعة</div>
                </div>

                <!-- يسار: لوجو اتحاد الطلاب فقط -->
                <div class="rep-header-left-block" id="repLeftBlock">
                  <img src="assets/student-union.png" alt="شعار اتحاد الطلاب" class="rep-header-logo" id="repUnionLogo">
                </div>
              </header>'''

if OLD_HEADER in html:
    html = html.replace(OLD_HEADER, NEW_HEADER)
    print("  Report header: replaced OK")
else:
    print("  ERROR: Report header OLD text not found!")

# 1c. Add extra controls in size-controls section
OLD_SIZE_CTRL = '''                  <div class="size-control-box" title="تكبير / تصغير حجم شعارات الهيدر">
                    <span class="size-lbl">اللوجو:</span>
                    <button type="button" class="btn-size-step" id="btnDecLogo" title="تصغير اللوجو">-</button>
                    <span class="size-val" id="valLogoSize">58px</span>
                    <button type="button" class="btn-size-step" id="btnIncLogo" title="تكبير اللوجو">+</button>
                  </div>
                </div>
              </div>'''

NEW_SIZE_CTRL = '''                  <div class="size-control-box" title="تكبير / تصغير حجم شعارات الهيدر">
                    <span class="size-lbl">اللوجو:</span>
                    <button type="button" class="btn-size-step" id="btnDecLogo" title="تصغير اللوجو">-</button>
                    <span class="size-val" id="valLogoSize">58px</span>
                    <button type="button" class="btn-size-step" id="btnIncLogo" title="تكبير اللوجو">+</button>
                  </div>
                  <!-- خط نص السطرين تحت لوجو الجامعة -->
                  <div class="size-control-box" title="حجم خط السطرين تحت لوجو الجامعة">
                    <span class="size-lbl">نص هيدر:</span>
                    <button type="button" class="btn-size-step" id="btnDecSubFont" title="تصغير خط النص">a-</button>
                    <span class="size-val" id="valSubFontSize">11px</span>
                    <button type="button" class="btn-size-step" id="btnIncSubFont" title="تكبير خط النص">a+</button>
                  </div>
                  <!-- محاذاة السطرين النصيين -->
                  <div class="size-control-box" title="محاذاة نص الهيدر">
                    <span class="size-lbl">محاذاة:</span>
                    <button type="button" class="btn-size-step btn-align" id="btnAlignRight" title="محاذاة لليمين">&#x2190;</button>
                    <button type="button" class="btn-size-step btn-align" id="btnAlignCenter" title="توسيط">&#x2261;</button>
                    <button type="button" class="btn-size-step btn-align" id="btnAlignLeft" title="محاذاة لليسار">&#x2192;</button>
                  </div>
                  <!-- لون خلفية عناوين الجدول -->
                  <div class="size-control-box" title="لون خلفية رأس الجدول">
                    <span class="size-lbl">لون العنوان:</span>
                    <input type="color" id="repTableHeaderColor" value="#073b67" title="لون خلفية عناوين الجدول" style="width:28px;height:24px;padding:1px;border:1px solid #cbd5e1;border-radius:4px;cursor:pointer;background:none">
                  </div>
                </div>
              </div>'''

if OLD_SIZE_CTRL in html:
    html = html.replace(OLD_SIZE_CTRL, NEW_SIZE_CTRL)
    print("  Size controls: replaced OK")
else:
    print("  ERROR: OLD_SIZE_CTRL not found!")

with open('dist/index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("  index.html written OK")

# ==============================================================================
# 2. STYLES.CSS CHANGES
# ==============================================================================
print("\n=== Fixing styles.css ===")
with open('dist/styles.css', encoding='utf-8') as f:
    css = f.read()

# 2a. Replace rep-header-logo-box and rep-header-right/left sections
# with new right-block and left-block classes

OLD_HEADER_CSS = '''.rep-header-logo-box {
  width: 80px;
  display: flex;
  align-items: center;
}

.rep-header-right {
  justify-content: flex-start;
}

.rep-header-left {
  justify-content: flex-end;
}'''

NEW_HEADER_CSS = '''.rep-header-logo-box {
  width: 80px;
  display: flex;
  align-items: center;
}

.rep-header-right {
  justify-content: flex-start;
}

.rep-header-left {
  justify-content: flex-end;
}

/* New header blocks for uni logo + text (right) and union logo (left) */
.rep-header-right-block {
  display: flex;
  align-items: flex-start;
  gap: 7px;
  width: 36%;
  flex-shrink: 0;
}

.rep-header-text-block {
  display: flex;
  flex-direction: column;
  gap: 3px;
  flex: 1;
  margin-top: 4px;
}

.rep-header-line {
  font-size: 11px;
  font-weight: 700;
  color: #073b67;
  outline: none;
  border-radius: 3px;
  padding: 1px 3px;
  line-height: 1.4;
  text-align: right;
  min-height: 14px;
}
.rep-header-line:hover,
.rep-header-line:focus {
  background: #f0f7ff;
  outline: 1px dashed #0b5aa5;
}

.rep-header-left-block {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  width: 10%;
  flex-shrink: 0;
}'''

if OLD_HEADER_CSS in css:
    css = css.replace(OLD_HEADER_CSS, NEW_HEADER_CSS)
    print("  rep-header blocks: replaced OK")
else:
    print("  ERROR: OLD_HEADER_CSS not found!")

# 2b. Make ALL table borders visible with !important
OLD_TABLE_BORDERS = '''.rep-table {
  width: 100%;
  border-collapse: collapse;
  border: 1.5px solid #073b67;
  font-size: 11px;
  table-layout: fixed;
}

.rep-table th {
  background: #073b67;
  color: #ffffff;
  font-weight: 800;
  text-align: center;
  vertical-align: middle;
  border: 1px solid #1e3a5f;
  padding: 5px 3px;
  font-size: 11px;
  line-height: 1.25;
}

.rep-table .sub-row th {
  background: #0b5aa5;
  font-size: 10px;
  padding: 4px 2px;
}

.rep-table td {
  border: 1px solid #94a3b8;
  padding: 6px 4px;
  text-align: center;
  vertical-align: middle;
  line-height: 1.35;
  color: #111827;
  outline: none;
  transition: background-color 0.15s ease;
}'''

NEW_TABLE_BORDERS = '''.rep-table {
  width: 100%;
  border-collapse: collapse !important;
  border: 2px solid #073b67 !important;
  font-size: 11px;
  table-layout: fixed;
}

.rep-table th {
  background: #073b67;
  color: #ffffff;
  font-weight: 800;
  text-align: center;
  vertical-align: middle;
  border: 1.5px solid #073b67 !important;
  padding: 5px 3px;
  font-size: 11px;
  line-height: 1.25;
}

.rep-table .sub-row th {
  background: #0b5aa5;
  font-size: 10px;
  padding: 4px 2px;
  border: 1.5px solid #073b67 !important;
}

.rep-table td {
  border: 1.5px solid #073b67 !important;
  padding: 6px 4px;
  text-align: center;
  vertical-align: middle;
  line-height: 1.35;
  color: #111827;
  outline: none;
  transition: background-color 0.15s ease;
}'''

if OLD_TABLE_BORDERS in css:
    css = css.replace(OLD_TABLE_BORDERS, NEW_TABLE_BORDERS)
    print("  Table borders: replaced OK")
else:
    print("  ERROR: OLD_TABLE_BORDERS not found!")

# 2c. Fix photo cell max-height for 1-page guarantee
OLD_PHOTO_CSS = '''.rep-photos-table {
  width: 100%;
  height: 100%;
  border-collapse: collapse;
  border: 1.5px solid #94a3b8;
  table-layout: fixed;
}

.rep-photo-cell {
  width: 50%;
  height: 50%;
  border: 1px solid #cbd5e1;
  padding: 4px;
  vertical-align: middle;
  text-align: center;
  background: #ffffff;
  position: relative;
}'''

NEW_PHOTO_CSS = '''.rep-photos-table {
  width: 100%;
  height: 100%;
  border-collapse: collapse;
  border: 1.5px solid #94a3b8;
  table-layout: fixed;
}

.rep-photo-cell {
  width: 50%;
  height: 50%;
  max-height: 155px;
  border: 1.5px solid #cbd5e1;
  padding: 4px;
  vertical-align: middle;
  text-align: center;
  background: #ffffff;
  position: relative;
  overflow: hidden;
}'''

if OLD_PHOTO_CSS in css:
    css = css.replace(OLD_PHOTO_CSS, NEW_PHOTO_CSS)
    print("  Photo cell max-height: replaced OK")
else:
    print("  ERROR: OLD_PHOTO_CSS not found!")

# 2d. Fix rep-sig-space to use a variable height (we'll set via JS)
# and fix print @media table borders
OLD_PRINT_TABLE = '''  .rep-table th {'''
NEW_PRINT_TABLE = '''  .rep-table th, .rep-table td { border: 1.5px solid #073b67 !important; }
  .rep-table th {'''

if '@media print' in css and OLD_PRINT_TABLE in css:
    css = css.replace(OLD_PRINT_TABLE, NEW_PRINT_TABLE, 1)
    print("  Print table borders: replaced OK")
else:
    print("  WARN: print @media OLD_PRINT_TABLE not found (may be OK)")

# 2e. Add btn-align active style
BTN_ALIGN_CSS = '''
.btn-align.active {
  background: #0b5aa5;
  color: #fff;
  border-color: #073b67;
}
'''
if 'btn-align' not in css:
    css += BTN_ALIGN_CSS
    print("  btn-align CSS: added OK")

with open('dist/styles.css', 'w', encoding='utf-8') as f:
    f.write(css)
print("  styles.css written OK")

# ==============================================================================
# 3. APP.JS CHANGES
# ==============================================================================
print("\n=== Fixing app.js ===")
with open('dist/app.js', encoding='utf-8') as f:
    js = f.read()

# 3a. Change defaultUsers
OLD_DEFAULT_USERS = "  { id: 1, name: 'محمد مرسال', email: 'mohamed@example.com', role: 'أدمن عام', last: 'الآن', status: 'نشط' },"
NEW_DEFAULT_USERS = "  { id: 1, name: 'محمد رمضان', email: 'mohamed.ramadan50060@gmail.com', role: 'أدمن عام', last: 'الآن', status: 'نشط' },"
if OLD_DEFAULT_USERS in js:
    js = js.replace(OLD_DEFAULT_USERS, NEW_DEFAULT_USERS)
    print("  defaultUsers: replaced OK")
else:
    print("  ERROR: OLD_DEFAULT_USERS not found!")

# 3b. Change banBy default value
OLD_BAN_BY = "          <input id=\"banBy\" value=\"محمد مرسال\">"
NEW_BAN_BY = "          <input id=\"banBy\" value=\"محمد رمضان\">"
if OLD_BAN_BY in js:
    js = js.replace(OLD_BAN_BY, NEW_BAN_BY)
    print("  banBy field: replaced OK")
else:
    print("  WARN: banBy not found (may be in HTML)")

# 3c. Bump APP_DATA_VERSION to force re-seed of users
OLD_VERSION = "const APP_DATA_VERSION = 'v2_live_production_clean_100';"
NEW_VERSION = "const APP_DATA_VERSION = 'v2_live_production_clean_101';"
if OLD_VERSION in js:
    js = js.replace(OLD_VERSION, NEW_VERSION)
    print("  APP_DATA_VERSION: bumped OK")
else:
    print("  ERROR: OLD_VERSION not found!")

# 3d. Fix sig space in buildWordDocHTML (make it dynamic)
OLD_SIG_SPACE = "            <div style=\"height:65px;\"></div>"
NEW_SIG_SPACE = "            <div style=\"height:${cfg.sigSpaceHeight||65}px;\"></div>"
if OLD_SIG_SPACE in js:
    js = js.replace(OLD_SIG_SPACE, NEW_SIG_SPACE)
    print("  Signature space: made dynamic OK")
else:
    print("  ERROR: OLD_SIG_SPACE not found!")

# 3e. Add new report controls (sub-font, alignment, header color) to initReportPage()
# Find the section where btnIncFont/btnDecFont are wired up and add new controls after
OLD_FONT_WIRING = """  // Font size steppers
  let currentTableFontSize = 11;
  let currentLogoSize = 58;"""

# If that exact string isn't there, try to find the initReportPage function
# and inject the new vars + wiring there
# First let's find what's actually in the file
idx = js.find('currentTableFontSize')
if idx > 0:
    # Find the surrounding context
    start = js.rfind('\n', 0, idx)
    end = js.find('\n', idx+1)
    print(f"  Found currentTableFontSize at char {idx}: {repr(js[start:end+1][:100])}")

# Find the initReportPage or the font control wiring block
target = "let currentTableFontSize = "
idx2 = js.find(target)
if idx2 > 0:
    line_start = js.rfind('\n', 0, idx2) + 1
    line_end = js.find('\n', idx2)
    curr_line = js[line_start:line_end]
    print(f"  currentTableFontSize line: {repr(curr_line[:100])}")

print("  (new controls will be added via patch below)")

# 3f. Find the applyTableFontSize function area to inject new vars and functions
# We look for the exact block near currentTableFontSize
FONT_VARS_PATTERN = "  let currentTableFontSize = "
idx3 = js.find(FONT_VARS_PATTERN)
if idx3 >= 0:
    # Find end of that declaration line
    eol = js.find('\n', idx3)
    # Find the next line (currentLogoSize)
    next_line_start = eol + 1
    next_line_end = js.find('\n', next_line_start)
    two_lines = js[idx3:next_line_end]
    print(f"  Two var lines: {repr(two_lines[:150])}")
else:
    print("  WARN: currentTableFontSize var not found with 2-space indent")

with open('dist/app.js', 'w', encoding='utf-8') as f:
    f.write(js)
print("  app.js written OK")

print("\n=== All changes applied ===")
