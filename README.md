# Clearview Themes for Home Assistant

Calm, colourful and readable themes for people who find standard dashboards hard work, including people with ADHD, autism, dyslexia or visual stress, low vision, or colour blindness. They are an alternative to plain black-and-white high-contrast themes.

![Preview of all 12 themes](images/preview.png)

## What's included

Twelve themes: six backgrounds, each in two strengths.

| Background | Standard | Large |
|---|---|---|
| Cream | `Clearview Cream` | `Clearview Cream Large` |
| Pale Blue | `Clearview Pale Blue` | `Clearview Pale Blue Large` |
| Pale Green | `Clearview Pale Green` | `Clearview Pale Green Large` |
| Peach | `Clearview Peach` | `Clearview Peach Large` |
| Lilac | `Clearview Lilac` | `Clearview Lilac Large` |
| Calm Dark (evening, light-sensitive) | `Clearview Calm Dark` | `Clearview Calm Dark Large` |

- **Standard**: text at 110%, soft dark-slate text, normal weight. Calmer and less stark.
- **Large**: text at 130%, near-black text, heavier weight. For low vision or tired eyes.

## Design choices, and why

- **Tinted, not white.** Dyslexia style guides (for example the British Dyslexia Association's) advise cream or soft pastel backgrounds instead of bright white, to cut glare. Some autistic people and people with visual stress also say a particular tint makes text easier to read.
- **Your tint is personal.** The research on coloured overlays is mixed. Some studies found autistic children read faster with a chosen overlay (Ludlow, Wilkins and Heaton, 2006), but systematic reviews have not found strong evidence that one colour helps everyone. So there's no single best colour here. Try each one and keep the one that feels easiest.
- **Strong contrast without glare.** Body text meets WCAG AAA (7:1) on every background. Secondary text meets AA (4.5:1). Icons and state colours are at least 3:1. The contrast is checked by the script that generates the themes.
- **Colour-blind aware.** State colours are a muted blue, amber, bluish-green and vermillion, after the Okabe-Ito palette. "On" is amber and "Off" is grey, so state never depends on telling red from green. (The Spook integration also ships Red-Green and Blue-Yellow colour-blind themes.)
- **Calm.** Muted, low-saturation colours, flat cards with a thin border instead of shadows, and roomy 1.6 line spacing. Less visual noise helps with focus.
- **Readable font.** The themes use Atkinson Hyperlegible (designed by the Braille Institute for low vision) or Lexend when they are installed on the device, and otherwise fall back to Verdana or Tahoma.

## Install

### With HACS
1. HACS → ⋮ → **Custom repositories** → add this repository's URL, type **Theme**.
2. Find **Clearview Themes** in HACS and download it.
3. Run the **Reload themes** action (`frontend.reload_themes`) or restart.

### By hand
1. Make sure `configuration.yaml` has:
   ```yaml
   frontend:
     themes: !include_dir_merge_named themes
   ```
2. Copy `themes/clearview-themes.yaml` into your `config/themes/` folder.
3. Run **Reload themes**.

## Use

Pick a theme per person and per device at **Profile → Theme**. This does not change anyone else's view. To set one for the whole house, use the `frontend.set_theme` action.

## Adjusting

Each theme is a list of plain settings you can edit:

- `ha-font-size-scale` sets text size (1.0 = normal).
- `ha-font-weight-normal` sets text weight (400 = regular, 500 = medium, 600 = semi-bold).
- `primary-background-color` and `ha-card-background` set the tint.
- `primary-text-color` sets the text colour.

Save, then run **Reload themes**. No restart is needed.

To change all the themes at once, edit the colours in `tools/generate.py` and run `python3 tools/generate.py` from the repository root. It rebuilds the theme file and reports any colour that falls below the contrast targets.

## Sources

- British Dyslexia Association, *Dyslexia Style Guide*
- Ludlow, Wilkins and Heaton (2006), *The effect of coloured overlays on reading ability in children with autism*, J Autism Dev Disord
- Griffiths et al. (2016), *The effect of coloured overlays and lenses on reading: a systematic review of the literature*, Ophthalmic Physiol Opt
- W3C, WCAG 2.2 contrast criteria 1.4.3, 1.4.6 and 1.4.11
- Okabe and Ito, *Color Universal Design*

## Licence

MIT
