"""Tiny helper to write Power BI report pages (PBIR format) from a Python spec.

Used to lay out the CodeAlpha dashboards: every visual is a real Power BI visual
bound to the model's fields/measures. Open the .pbip in Power BI Desktop to edit them.
"""
import json
import os
import re
import shutil
import uuid
import hashlib

SCHEMA = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/"
VC_SCHEMA = SCHEMA + "visualContainer/2.0.0/schema.json"
PAGE_SCHEMA = SCHEMA + "page/2.0.0/schema.json"
PAGES_SCHEMA = SCHEMA + "pagesMetadata/1.0.0/schema.json"


def lit(v):
    return {"expr": {"Literal": {"Value": v}}}


def s(text):  # string literal
    return lit("'" + str(text).replace("'", "''") + "'")


def num(n, suffix="D"):
    return lit(str(n) + suffix)


def boolean(b):
    return lit("true" if b else "false")


def color(hexcode):
    return {"solid": {"color": s(hexcode)}}


def field(kind, table, prop):
    if kind == "a":   # average of a column
        return {"Aggregation": {"Expression": {"Column": {"Expression": {"SourceRef": {"Entity": table}},
                                                          "Property": prop}}, "Function": 1}}
    key = "Measure" if kind == "m" else "Column"
    return {key: {"Expression": {"SourceRef": {"Entity": table}}, "Property": prop}}


def proj(spec, active=False):
    kind, table, prop = spec[:3]
    p = {"field": field(kind, table, prop), "queryRef": "%s.%s" % (table, prop), "nativeQueryRef": prop}
    if kind == "a":
        p["queryRef"] = "Average(%s.%s)" % (table, prop)
        p["nativeQueryRef"] = "Average of " + prop
    if len(spec) > 3 and spec[3]:
        p["displayName"] = spec[3]
    if active:
        p["active"] = True
    return p


def hid(seed=None):
    if seed is None:
        return uuid.uuid4().hex[:20]
    return hashlib.md5(seed.encode("utf-8")).hexdigest()[:20]


class Page:
    def __init__(self, title, bg="#F3F5F8"):
        self.title = title
        self.bg = bg
        self.visuals = []
        self.name = hid("page:" + title)
        self.z = 0

    def add(self, visual_type, x, y, w, h, roles=None, title=None, objects=None, container=None,
            sort=None, sync=None, name=None):
        self.z += 1
        v = {"visualType": visual_type, "drillFilterOtherVisuals": True}
        if roles:
            qs = {}
            for role, specs in roles.items():
                qs[role] = {"projections": [proj(sp) for sp in specs]}
            q = {"queryState": qs}
            if sort:
                q["sortDefinition"] = {"sort": [{"field": field(*sort[0]), "direction": sort[1]}], "isDefaultSort": True}
            v["query"] = q
        if objects:
            v["objects"] = objects
        vco = {}
        if title:
            vco["title"] = [{"properties": {"show": boolean(True), "text": s(title),
                                            "fontSize": num(12, "D"), "bold": boolean(True),
                                            "fontColor": color("#1F2933")}}]
        if container != "none":
            vco["background"] = [{"properties": {"show": boolean(True), "color": color("#FFFFFF"),
                                                 "transparency": num(0)}}]
            vco["border"] = [{"properties": {"show": boolean(True), "color": color("#DDE3EA"),
                                             "radius": num(6)}}]
        if vco:
            v["visualContainerObjects"] = vco
        out = {"$schema": VC_SCHEMA, "name": name or hid("%s:%d" % (self.name, self.z)),
               "position": {"x": x, "y": y, "z": self.z, "height": h, "width": w, "tabOrder": self.z},
               "visual": v}
        if sync:
            out["visual"]["syncGroup"] = {"groupName": sync, "fieldChanges": True, "filterChanges": True}
        self.visuals.append(out)
        return out

    # ---- convenience wrappers -------------------------------------------------
    def text(self, x, y, w, h, runs, size=12, bold=False, fcolor="#1F2933", bg=None):
        paragraphs = [{"textRuns": [{"value": runs, "textStyle": {
            "fontSize": "%dpt" % size, "fontWeight": "bold" if bold else "normal", "color": fcolor}}]}]
        v = self.add("textbox", x, y, w, h, objects={"general": [{"properties": {"paragraphs": paragraphs}}]},
                     container="none")
        if bg:
            v["visual"]["visualContainerObjects"] = {"background": [{"properties": {
                "show": boolean(True), "color": color(bg), "transparency": num(0)}}]}
        return v

    def card(self, x, y, w, h, measure, table="KPIs", title=None):
        obj = {"labels": [{"properties": {"labelDisplayUnits": num(1)}}],
               "categoryLabels": [{"properties": {"show": boolean(False)}}]}
        return self.add("card", x, y, w, h, {"Values": [("m", table, measure)]}, title=title, objects=obj)

    def slicer(self, x, y, w, h, tbl, col, mode="Dropdown", sync=None, title=None):
        obj = {"data": [{"properties": {"mode": s(mode)}}],
               "header": [{"properties": {"show": boolean(False)}}]}
        return self.add("slicer", x, y, w, h, {"Values": [("c", tbl, col)]}, title=title, objects=obj, sync=sync)

    def write(self, root, order_index):
        pdir = os.path.join(root, "definition", "pages", self.name)
        os.makedirs(os.path.join(pdir, "visuals"), exist_ok=True)
        page = {"$schema": PAGE_SCHEMA, "name": self.name, "displayName": self.title,
                "displayOption": "FitToPage", "height": 720, "width": 1280,
                "objects": {"background": [{"properties": {"color": color(self.bg), "transparency": num(0)}}]}}
        with open(os.path.join(pdir, "page.json"), "w", encoding="utf-8") as f:
            json.dump(page, f, indent=2)
        for v in self.visuals:
            vdir = os.path.join(pdir, "visuals", v["name"])
            os.makedirs(vdir, exist_ok=True)
            with open(os.path.join(vdir, "visual.json"), "w", encoding="utf-8") as f:
                json.dump(v, f, indent=2)


def write_report(report_root, pages):
    """Replace all pages in <report_root>/definition with the given Page objects."""
    pages_dir = os.path.join(report_root, "definition", "pages")
    os.makedirs(pages_dir, exist_ok=True)
    meta = os.path.join(pages_dir, "pages.json")
    if os.path.exists(meta):  # reuse the first page that Power BI created (files cannot be deleted here)
        with open(meta, encoding="utf-8") as f:
            first = json.load(f)["pageOrder"][0]
        pages[0].name = first
    for i, p in enumerate(pages):
        p.write(report_root, i)
    with open(os.path.join(pages_dir, "pages.json"), "w", encoding="utf-8") as f:
        json.dump({"$schema": PAGES_SCHEMA, "pageOrder": [p.name for p in pages],
                   "activePageName": pages[0].name}, f, indent=2)


def apply_theme(report_root, theme_name, theme):
    """Register a custom theme (colors, fonts) for the report."""
    res = os.path.join(report_root, "StaticResources", "RegisteredResources")
    os.makedirs(res, exist_ok=True)
    fname = theme_name + ".json"
    with open(os.path.join(res, fname), "w", encoding="utf-8") as f:
        json.dump(theme, f, indent=2)
    rp = os.path.join(report_root, "definition", "report.json")
    with open(rp, encoding="utf-8") as f:
        rep = json.load(f)
    rep["themeCollection"]["customTheme"] = {"name": fname, "reportVersionAtImport": {
        "visual": "2.0.0", "report": "3.0.0", "page": "2.0.0"}, "type": "RegisteredResources"}
    pk = [p for p in rep["resourcePackages"] if p["name"] == "RegisteredResources"]
    item = {"name": fname, "path": fname, "type": "CustomTheme"}
    if pk:
        pk[0]["items"] = [i for i in pk[0]["items"] if i["name"] != fname] + [item]
    else:
        rep["resourcePackages"].append({"name": "RegisteredResources", "type": "RegisteredResources",
                                        "items": [item]})
    with open(rp, "w", encoding="utf-8") as f:
        json.dump(rep, f, indent=2)


def patch_tmdl(model_def, formats, hide_columns=(), column_formats=None, sort_by=None, data_cat=None):
    """Set number formats on measures, hide helper columns, set column formats.

    formats: list of (regex, formatString) - first match wins, applied to measure names.
    """
    tdir = os.path.join(model_def, "tables")
    for fn in os.listdir(tdir):
        path = os.path.join(tdir, fn)
        with open(path, encoding="utf-8") as f:
            lines = f.read().split("\n")
        out, cur_m, in_measure = [], None, False
        for ln in lines:
            m = re.match(r"^\tmeasure (.+?) =", ln)
            if m:
                cur_m = m.group(1).strip("'")
                in_measure = True
            elif re.match(r"^\t(column|partition|hierarchy|table)\b", ln) or re.match(r"^table\b", ln):
                in_measure = False
                cur_m = None
            if in_measure and re.match(r"^\t\tformatString:", ln):
                continue  # dropped, re-added below
            if in_measure and re.match(r"^\t\tannotation PBI_FormatHint", ln):
                continue
            if in_measure and re.match(r"^\t\tlineageTag:", ln):
                for pat, fmt in formats:
                    if re.search(pat, cur_m):
                        out.append("\t\tformatString: " + fmt)
                        break
            out.append(ln)
            cm = re.match(r"^\tcolumn (.+)$", ln)
            if cm:
                cname = cm.group(1).strip("'")
                if cname in hide_columns:
                    out.append("\t\tisHidden")
                tname = fn[:-5]
                if sort_by and (tname, cname) in sort_by:
                    out.append("\t\tsortByColumn: " + sort_by[(tname, cname)])
                if data_cat and (tname, cname) in data_cat:
                    out.append("\t\tdataCategory: " + data_cat[(tname, cname)])
        txt = "\n".join(out)
        for key in ("sortByColumn", "dataCategory"):
            txt = re.sub(r"(\t\t%s: [^\n]+\n)(?:\t\t%s: [^\n]+\n)+" % (key, key), r"\1", txt)
        while "\t\tisHidden\n\t\tisHidden\n" in txt:
            txt = txt.replace("\t\tisHidden\n\t\tisHidden\n", "\t\tisHidden\n")
        # keep only the first copy of single-valued column properties (Power BI re-saves them in its own place)
        ded, seen = [], set()
        for ln in txt.split("\n"):
            if re.match(r"^\t(column|measure|partition|hierarchy)\b", ln) or re.match(r"^table\b", ln):
                seen = set()
            km = re.match(r"^\t\t(sortByColumn|dataCategory|isHidden)\b", ln)
            if km:
                if km.group(1) in seen:
                    continue
                seen.add(km.group(1))
            ded.append(ln)
        txt = "\n".join(ded)
        if column_formats:
            for (tbl, col), fmt in column_formats.items():
                if fn == tbl + ".tmdl":
                    pat = re.compile(r"(\tcolumn %s\n(?:\t\t.*\n)*?)(\t\tsummarizeBy: )\w+" % re.escape(col))
                    txt = pat.sub(lambda mo: mo.group(1) + mo.group(2) + "none", txt, count=1)
        with open(path, "w", encoding="utf-8") as f:
            f.write(txt)
