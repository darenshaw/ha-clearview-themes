# Clearview Themes for Home Assistant

Calm, colourful and readable themes for people who find standard dashboards hard work, including people with ADHD, autism, dyslexia or visual stress, low vision, or colour blindness. They are an alternative to plain black-and-white high-contrast themes.

This repository is the themes on their own, for people happy to edit YAML. For on-screen controls instead, see [Clearview UI](https://github.com/darenshaw/ha-clearview-integration).

![Preview of all 20 themes](https://raw.githubusercontent.com/darenshaw/ha-clearview-themes/main/images/preview.png)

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

## Changing the settings (YAML)

> **Prefer buttons and sliders?** [Clearview UI](https://github.com/darenshaw/ha-clearview-integration) is an add-on integration that lets you change the background, text size, weight, contrast and invert from Home Assistant's Settings screen, with no YAML.

Each theme is a block of settings in `themes/clearview-themes.yaml`. To change one:

1. Open the file. The **File editor** or **Studio Code Server** add-on works well.
2. Find the theme by its name, for example `"Clearview Cream":`.
3. Change the values you want (see the table below). Keep the quote marks.
4. Save, then run **Reload themes**: Developer tools → Actions → `frontend.reload_themes` → Perform action. You don't need to restart.

| Setting | What it does | Example values |
|---|---|---|
| `ha-font-size-scale` | Text size | `"1.0"` normal, `"1.3"` 30% bigger, `"1.6"` 60% bigger |
| `ha-font-weight-normal` | How bold normal text is | `"400"` regular, `"500"` medium, `"600"` bold |
| `ha-font-weight-medium` / `ha-font-weight-bold` | Headings and labels | usually 100 and 200 above the normal weight |
| `ha-tile-info-primary-font-size` | Tile card name size | `"17px"`, `"21px"` |
| `primary-background-color` | Page background tint | `"#F3ECD7"` (cream) |
| `ha-card-background` | Card colour | a slightly lighter shade of the page colour |
| `primary-text-color` | Main text colour | `"#2E3338"` (soft), `"#161A1E"` (strong) |
| `secondary-text-color` | Smaller, secondary text | `"#4E555B"` |
| `ha-line-height-normal` | Space between lines | `"1.6"` |

**Tip: keep your own version in a separate file.** Updates to Clearview replace `clearview-themes.yaml`, so any edits in it would be lost. (Clearview UI 1.1.3 and later leaves the file alone if you added it yourself, but it does overwrite a copy that it created.) Instead, copy the whole block for the theme you like into a new file such as `themes/my-clearview.yaml`, change its name in quotes (for example `"Clearview Cream (Mum)":`), and edit it there. Then pick that name in your profile.

**Check your colours stay readable.** Main text should have a contrast of at least 7:1 against the background. You can check any pair at [WebAIM's contrast checker](https://webaim.org/resources/contrastchecker/).

### Changing every theme at once (advanced)

The colours live in `tools/palette.py`. Edit them there, then run `python3 tools/generate.py` from the repository root. It rebuilds `themes/clearview-themes.yaml` and stops with a list of problems if any colour pair falls below the contrast targets.

## Sources

- British Dyslexia Association, *Dyslexia Style Guide*
- Ludlow, Wilkins and Heaton (2006), *The effect of coloured overlays on reading ability in children with autism*, J Autism Dev Disord
- Griffiths et al. (2016), *The effect of coloured overlays and lenses on reading: a systematic review of the literature*, Ophthalmic Physiol Opt
- W3C, WCAG 2.2 contrast criteria 1.4.3, 1.4.6 and 1.4.11
- Okabe and Ito, *Color Universal Design*

## Licence

MIT
