# REP VVS — hemsida

Statisk webbplats för [REP VVS](https://repvvs.ax/), byggd från det godkända utkastet (Page). Innehållet är på svenska.

Publicerbara filer ligger i `public/`. Det finns inget byggsteg utöver `echo ok`.

## Lokal förhandsvisning

```bash
python3 -m http.server 8080 --directory public
```

Öppna sedan http://127.0.0.1:8080/

## Render

`render.yaml` beskriver en statisk sajt (`repvvs-web`) med säkerhetshuvuden. Först publiceras den på en testadress (`*.onrender.com`). Anpassa inte DNS och koppla inte `repvvs.ax` förrän testadressen är godkänd.

- Publiceringskatalog: `./public`
- Byggkommando: `echo ok`
- Region i Blueprint: Frankfurt

## Integritet

Sajten använder inte kakor, inte spårning och inte typsnitt från CDN. Source Sans 3 (SIL Open Font License) ligger i `public/fonts/`.


## Bildkällor

Hero-bilden på startsidan är en beskuren version av fotografiet
[A modern heat pump unit is installed outside a house, set on a wooden platform](https://commons.wikimedia.org/wiki/File:A_modern_heat_pump_unit_is_installed_outside_a_house,_set_on_a_wooden_platform.jpg)
av [Shixart1985](https://commons.wikimedia.org/wiki/User:Shixart1985), Wikimedia Commons.
Licens: [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/).

Övriga fotografier kommer från REP VVS eget material.

Samma information finns på https://repvvs.ax/bildkallor/.
