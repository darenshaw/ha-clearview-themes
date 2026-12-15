# Clearview Themes for Home Assistant

Calm, colourful and readable themes for people who find standard dashboards hard work, including people with ADHD, autism, dyslexia or visual stress, low vision, or colour blindness. They are an alternative to plain black-and-white high-contrast themes.

![Preview of all 20 themes](images/preview.png)

## What's included

Twenty themes: ten backgrounds, each in two strengths.

| Background | Standard | Large |
|---|---|---|
| Cream | `Clearview Cream` | `Clearview Cream Large` |
| Pale Blue | `Clearview Pale Blue` | `Clearview Pale Blue Large` |
| Pale Green | `Clearview Pale Green` | `Clearview Pale Green Large` |
| Peach | `Clearview Peach` | `Clearview Peach Large` |
| Lilac | `Clearview Lilac` | `Clearview Lilac Large` |
| Rose | `Clearview Rose` | `Clearview Rose Large` |
| Aqua | `Clearview Aqua` | `Clearview Aqua Large` |
| Yellow | `Clearview Yellow` | `Clearview Yellow Large` |
| Grey | `Clearview Grey` | `Clearview Grey Large` |
| Calm Dark (evening, light-sensitive) | `Clearview Calm Dark` | `Clearview Calm Dark Large` |

- **Standard**: text at 110%, soft dark-slate text, normal weight. Calmer and less stark.
- **Large**: text at 130%, near-black text, heavier weight. For low vision or tired eyes.

## Design choices, and why

- **Tinted, not white.** Dyslexia style guides (for example the British Dyslexia Association's) advise cream or soft pastel backgrounds instead of bright white, to cut glare. Some autistic people and people with visual stress also say a particular tint makes text easier to read.
- **The colours match common reading overlays.** Overlay sets used by opticians and schools (for example Intuitive Overlays and Crossbow) usually include rose, yellow, orange (peach), mint and lime green, aqua, blue, purple (lilac) and grey. Clearview has a soft version of each, plus cream.
- **Your tint is personal.** The research on coloured overlays is mixed. Some studies found autistic children read faster with a chosen overlay (Ludlow, Wilkins and Heaton, 2006), but systematic reviews have not found strong evidence that one colour helps everyone. So there's no single best colour here. Try each one and keep the one that feels easiest.
- **Strong contrast without glare.** Body text meets WCAG AAA (7:1) on every background. Secondary text meets AA (4.5:1). Icons and state colours are at least 3:1. The contrast is checked by the script that generates the themes.
- **Colour-blind aware.** State colours are a muted blue, amber, bluish-green and vermillion, after the Okabe-Ito palette. "On" is amber and "Off" is grey, so state never depends on telling red from green. (The Spook integration also ships Red-Green and Blue-Yellow colour-blind themes.)
- **Calm.** Muted, low-saturation colours, flat cards with a thin border instead of shadows, and roomy 1.6 line spacing. Less visual noise helps with focus.
- **Readable font.** The themes use Atkinson Hyperlegible (designed by the Braille Institute for low vision) or Lexend when they are installed on the device, and otherwise fall back to Verdana or Tahoma.

## Install

This takes about 5 minutes, in 4 steps.

**Before you start:** installing changes nothing you can see. Your screens stay exactly as they are until **you** pick a Clearview theme in step 4. You can switch back at any time, and it only affects your own view.

You need [HACS](https://hacs.xyz) installed. If you don't have it, see **Install without HACS** below.

### Step 1: Open Clearview in HACS

Tap this button. It opens Home Assistant at the right page.

[![Open in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=darenshaw&repository=ha-clearview-themes&category=theme)

If Home Assistant asks "Add custom repository?", tap **Add**.

### Step 2: Download

Tap **Download** at the bottom right, then tap **Download** again to confirm.

### Step 3: Load the themes

Tap this button, then tap **Perform action**.

[![Reload themes](https://my.home-assistant.io/badges/developer_call_service.svg)](https://my.home-assistant.io/redirect/developer_call_service/?service=frontend.reload_themes)

Nothing visible happens. That's expected.

### Step 4: Choose your theme

Tap this button to open your profile.

[![Open your profile](https://my.home-assistant.io/badges/profile.svg)](https://my.home-assistant.io/redirect/profile/)

Under **Theme**, pick any name that starts with **Clearview**. The change happens straight away.

**Not sure which one?** Start with **Clearview Cream**. Try the others over a few days, and keep the one that feels easiest to read. If the text looks small, choose the same colour with **Large** at the end.

### How to go back

Open your profile (the button in step 4). Under **Theme**, choose **Use default theme**. Everything goes back to how it was.

### If you don't see the themes

Your Home Assistant needs these lines in `configuration.yaml`. Most setups already have them.

```yaml
frontend:
  themes: !include_dir_merge_named themes
```

If they're missing, add them, restart Home Assistant, and then do step 4 again.

### Install without HACS

1. Download [clearview-themes.yaml](themes/clearview-themes.yaml).
2. Put it in the `themes` folder inside your Home Assistant `config` folder. If the folder doesn't exist, create it.
3. Do steps 3 and 4 above.

## Set it for someone else

Each person picks their own theme, on each device, in their own profile. To set one theme for everybody, use the `frontend.set_theme` action.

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
