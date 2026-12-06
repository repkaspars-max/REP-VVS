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

Bildkällor redovisas på sidan /bildkallor/. Egna installationer och porträtt är REP VVS fotografier; bakgrundsbilden på kontaktsidan (tece1) har inte bekräftat ursprung.

Samma information finns på https://repvvs.ax/bildkallor/.
