"""Generates themes/clearview-themes.yaml and checks WCAG contrast.
Run from the repository root: python3 tools/generate.py"""
def lum(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
def cr(a,b):
    la,lb=sorted([lum(a),lum(b)],reverse=True); return (la+0.05)/(lb+0.05)

tints = {
 # name: (page bg, card bg, header bg, divider)
 "Cream":      ("#F3ECD7","#FAF6EA","#E6DCBE","#D8CDAE"),
 "Pale Blue":  ("#DCE8F1","#EEF4F9","#C7D9E7","#B9CCDB"),
 "Pale Green": ("#DDEBDA","#EEF6EC","#C8DEC3","#B8CFB3"),
 "Peach":      ("#F5E1D2","#FBF0E7","#EDCDB6","#DDBFA8"),
 "Lilac":      ("#E7E1EF","#F3F0F8","#D6CCE3","#C8BED6"),
 "Rose":       ("#F4DFE3","#FBEFF1","#EACBD2","#DBBAC2"),
 "Aqua":       ("#D7EDEC","#ECF7F6","#C0E0DE","#AFD0CE"),
 "Yellow":     ("#F6F0C4","#FBF8E2","#EBE2A6","#DAD198"),
 "Grey":       ("#E4E4E2","#F2F2F0","#D2D2CF","#C3C3C0"),
}
light_pal = dict(accent="#285B74", active="#8F5A00", success="#2B7461", warning="#8F6200", error="#93391F", info="#285B74", off="#5F676E")
dark = ("#22272B","#2C3237","#1B1F22","#3D454B")
dark_pal = dict(accent="#8EC3DB", active="#E7B65C", success="#7CC4AC", warning="#E2BE6E", error="#E59A85", info="#8EC3DB", off="#A4ABB1")

strength = {
 "":       dict(text="#2E3338", sec="#4E555B", dtext="#E8E3D8", dsec="#BDB8AD", scale="1.1", w_norm="400", w_med="500", w_bold="600", lh="1.6", tile1="17px", tile2="15px"),
 " Large": dict(text="#161A1E", sec="#30363C", dtext="#F4EFE4", dsec="#D6D1C6", scale="1.3", w_norm="500", w_med="600", w_bold="700", lh="1.6", tile1="21px", tile2="18px"),
}
FONT = "\"'Atkinson Hyperlegible', 'Lexend', Verdana, Tahoma, 'Segoe UI', Arial, sans-serif\""

def theme(name, bg, card, header, div, text, sec, pal, s, is_dark):
    errs=[]
    for lbl,fg,mn in [("text",text,7),("sec",sec,4.5),("accent",pal['accent'],4.5),("active",pal['active'],3),("error",pal['error'],4.5),("success",pal['success'],3),("warning",pal['warning'],3),("off",pal['off'],3)]:
        for bl,b in [("bg",bg),("card",card),("hdr",header)]:
            c=cr(fg,b)
            if c<mn: errs.append(f"{name} {lbl} on {bl}: {c:.2f}<{mn}")
    v = {
      "modes": None,
      "ha-font-family-body": FONT,
      "ha-font-family-heading": FONT,
      "ha-font-size-scale": f'"{s["scale"]}"',
      "ha-font-weight-normal": f'"{s["w_norm"]}"',
      "ha-font-weight-medium": f'"{s["w_med"]}"',
      "ha-font-weight-bold": f'"{s["w_bold"]}"',
      "ha-line-height-normal": f'"{s["lh"]}"',
      "ha-tile-info-primary-font-size": f'"{s["tile1"]}"',
      "ha-tile-info-secondary-font-size": f'"{s["tile2"]}"',
      "primary-background-color": f'"{bg}"',
      "secondary-background-color": f'"{header}"',
      "lovelace-background": f'"{bg}"',
      "card-background-color": f'"{card}"',
      "ha-card-background": f'"{card}"',
      "ha-card-border-radius": '"16px"',
      "ha-card-border-width": '"1px"',
      "ha-card-border-color": f'"{div}"',
      "ha-card-box-shadow": "none",
      "divider-color": f'"{div}"',
      "primary-text-color": f'"{text}"',
      "secondary-text-color": f'"{sec}"',
      "text-primary-color": f'"{bg if is_dark else "#FFFFFF"}"',
      "disabled-text-color": f'"{pal["off"]}"',
      "primary-color": f'"{pal["accent"]}"',
      "accent-color": f'"{pal["active"]}"',
      "app-header-background-color": f'"{header}"',
      "app-header-text-color": f'"{text}"',
      "sidebar-background-color": f'"{header}"',
      "sidebar-text-color": f'"{text}"',
      "sidebar-icon-color": f'"{sec}"',
      "sidebar-selected-text-color": f'"{pal["accent"]}"',
      "sidebar-selected-icon-color": f'"{pal["accent"]}"',
      "state-icon-color": f'"{pal["off"]}"',
      "state-icon-active-color": f'"{pal["active"]}"',
      "state-active-color": f'"{pal["active"]}"',
      "state-inactive-color": f'"{pal["off"]}"',
      "state-unavailable-color": f'"{pal["off"]}"',
      "state-on-color": f'"{pal["active"]}"',
      "state-off-color": f'"{pal["off"]}"',
      "state-light-active-color": f'"{pal["active"]}"',
      "state-switch-active-color": f'"{pal["accent"]}"',
      "state-climate-heat-color": f'"{pal["error"]}"',
      "state-climate-cool-color": f'"{pal["accent"]}"',
      "error-color": f'"{pal["error"]}"',
      "warning-color": f'"{pal["warning"]}"',
      "success-color": f'"{pal["success"]}"',
      "info-color": f'"{pal["info"]}"',
      "switch-checked-color": f'"{pal["accent"]}"',
      "switch-checked-button-color": f'"{pal["accent"]}"',
      "switch-checked-track-color": f'"{pal["accent"]}"',
      "input-fill-color": f'"{card}"',
      "ha-color-form-background": f'"{card}"',
      "mdc-theme-primary": f'"{pal["accent"]}"',
      "markdown-code-background-color": f'"{header}"',
      "code-editor-background-color": f'"{card}"',
      "paper-dialog-background-color": f'"{card}"',
      "mdc-theme-surface": f'"{card}"',
    }
    out=[f'"Clearview {name}":']
    out.append("  modes:\n    light: {}" if not is_dark else "  modes:\n    dark: {}")
    for k,val in v.items():
        if k=="modes": continue
        out.append(f"  {k}: {val}")
    return "\n".join(out), errs

blocks=[];allerr=[]
for sname,s in strength.items():
    for tn,(bg,card,hdr,div) in tints.items():
        b,e=theme(tn+sname,bg,card,hdr,div,s["text"],s["sec"],light_pal,s,False); blocks.append(b); allerr+=e
    b,e=theme("Calm Dark"+sname,*dark,s["dtext"],s["dsec"],dark_pal,s,True); blocks.append(b); allerr+=e
print("\n".join(allerr) or "ALL CONTRAST CHECKS PASS")
header = open('tools/header.txt').read()
open('themes/clearview-themes.yaml','w').write(header+"\n\n".join(blocks)+"\n")
