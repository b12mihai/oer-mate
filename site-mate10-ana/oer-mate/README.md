# Mate10.ro — site unificat (Docusaurus)

Site educațional care unifică conținutul din:

- **`source/`** (fost Sphinx, RST) → **`chapters/MATEMATICA/`** (Markdown)
- **`info/`** (fost Jekyll) → **`chapters/INFORMATICA/`** (Markdown)

Structura urmează șablonul [oer-template](../oer-template/) (Open Education Hub + Docusaurus).

## Structura proiectului

```
oer-mate/
├── chapters/
│   ├── landing-page/README.md   # Pagina principală (Acasă)
│   ├── MATEMATICA/              # Conținut matematică (convertit din RST)
│   │   ├── media/               # Imagini Sphinx (copiați din source/images/)
│   │   └── ytvideos/            # Lecții video
│   └── INFORMATICA/             # Conținut informatică (din info/_info/)
├── config.yaml                  # Configurație oe_builder (flux Docker)
├── website/                     # Proiect Docusaurus (build local recomandat)
│   ├── docs/                    # Generat de scripts/sync-docs.sh
│   ├── docusaurus.config.js
│   └── sidebars.js
├── scripts/sync-docs.sh         # Copiază chapters/ → website/docs/
├── Makefile
└── Dockerfile                   # Build Docker (oe_builder)
```

## Pagina principală

Prima pagină (`/`) oferă două linkuri:

- **MATEMATICA** — manuale, lecții gimnaziu/liceu, programe, bacalaureat, admitere
- **INFORMATICA** — C++, structuri de date, VS Code, modele de rezolvare

---

## Utilizare locală (recomandat)

### Cerințe

- **Node.js 18** (16+ funcționează; evitați Node 24+ cu Docusaurus 2.1)
- **npm**

### Prima rulare

```console
cd oer-mate
make build-local
```

Aceasta:

1. sincronizează `chapters/` în `website/docs/` (`scripts/sync-docs.sh`)
2. instalează dependențele npm
3. generează site-ul static în `website/build/`

### Preview local

```console
make serve-local
```

Deschideți **http://localhost:3000** în browser.

### Editare conținut

1. Modificați fișierele `.md` din `chapters/MATEMATICA/` sau `chapters/INFORMATICA/`.
2. Rulați din nou:

```console
make build-local
make serve-local
```

Sau, pentru development cu reîncărcare automată:

```console
./scripts/sync-docs.sh
cd website && npm start
```

### 📄 Adăugare pagini noi (Tutorial complet)

#### Pasul 1: Creați fișierul markdown

Creați un fișier `.md` în folderul corespunzător:
- **Pentru MATEMATICA:** `chapters/MATEMATICA/nume-pagina.md`
- **Pentru INFORMATICA:** `chapters/INFORMATICA/nume-pagina.md`

**Exemplu:**
```bash
# Pentru o nouă pagină de matematică
touch chapters/MATEMATICA/geometrie-plana.md
```

#### Pasul 2: Adăugați frontmatter-ul

La începutul fișierului `.md`, adăugați:

```markdown
---
title: Titlul paginii care apare în browser
sidebar_position: 10
---
```

**Explicație:**
- `title` — titlul paginii (apare în tab-ul browser și ca heading principal)
- `sidebar_position` — poziția în meniu (numere mai mici = mai sus; nu e obligatoriu)

**Exemplu complet:**
```markdown
---
title: Geometrie Plană - Clase IX-X
sidebar_position: 5
---

# Geometrie Plană

Aceasta este prima pagină...
```

#### Pasul 3: Actualizați sidebar-ul

**IMPORTANT:** Fiecare pagină nouă trebuie adăugată în `website/sidebars.js` pentru a apărea în meniu.

Deschideți `website/sidebars.js` și adăugați o intrare nouă sub secțiunea corespunzătoare:

**Pentru MATEMATICA:**
```javascript
{
  type: 'doc',
  id: 'MATEMATICA/geometrie-plana',  // Trebuie să coincidă cu path-ul fișierului
  label: 'Geometrie Plană',           // Textul care apare în meniu
},
```

**Pentru INFORMATICA:**
```javascript
{
  type: 'doc',
  id: 'INFORMATICA/structuri-date',
  label: 'Structuri de Date',
},
```

**Exemplu din sidebars.js actual:**
```javascript
const sidebars = {
  sidebar: [
    {
      type: 'category',
      label: 'MATEMATICA',
      items: [
        {
          type: 'doc',
          id: 'MATEMATICA/manuale',
          label: 'Manuale',
        },
        // ... alte pagini ...
        {
          type: 'doc',
          id: 'MATEMATICA/geometrie-plana',  // ← NOUA PAGINĂ
          label: 'Geometrie Plană',
        },
      ],
    },
  ],
};
```

#### Pasul 4: Sincronizați și vizualizați

Rulați sync-ul și servorul de development:

```bash
# Terminal 1: Sincronizează fișierele
./scripts/sync-docs.sh

# Terminal 2: Pornește serverul (dacă nu e deja pornit)
cd website && npm start
```

Deschideți **http://localhost:3000** în browser. Pagina nouă va apărea în meniu!

#### Pasul 5: Build și deploy

Când sunteți mulțumit de conținut:

```bash
# Build local
make build-local

# Sau, pentru producție
# Încărcați website/build/ pe FTP (vezi secțiunea "Publicare pe FTP")
```

---

### 📐 Cum să utilizați LaTeX/KaTeX pentru ecuații matematice

Site-ul folosește **KaTeX** pentru a randa ecuații matematice. KaTeX este rapid și sigur (renderare la build-time, nu în browser).

#### Sintaxă de bază

**Ecuație inline** (pe aceeași linie cu text):
```markdown
Ecuația lui Euler este $e^{i\pi}+1=0$, una din cele mai frumoase formule.
```

**Ecuație display** (pe linie proprie, centrată):
```markdown
$$
\int_0^{+\infty} e^{-x^2}\,dx = \frac{\sqrt{\pi}}{2}
$$
```

#### Exemple complete

**1. Ecuații simple inline:**
```markdown
Soluția ecuației $ax + b = 0$ este $x = -\frac{b}{a}$.

Valoarea lui $\pi \approx 3.14159$.
```

**2. Fracții și exponenți:**
```markdown
$$
\frac{x^2 + 2x + 1}{x + 1} = x + 1 \quad (x \neq -1)
$$
```

**3. Rădăcini:**
```markdown
Discriminantul ecuației de gradul al doilea este $\Delta = b^2 - 4ac$.

$$
x = \frac{-b \pm \sqrt{\Delta}}{2a}
$$
```

**4. Sume și integrale:**
```markdown
Seria geometrică: $\sum_{n=0}^{\infty} r^n = \frac{1}{1-r}$ pentru $|r| < 1$.

$$
\int_a^b f(x)\,dx = F(b) - F(a)
$$
```

**5. Sisteme de ecuații:**
```markdown
$$
\begin{cases}
x + y = 5 \\
2x - y = 1
\end{cases}
$$
```

**6. Matrice:**
```markdown
$$
A = \begin{pmatrix}
1 & 2 & 3 \\
4 & 5 & 6 \\
7 & 8 & 9
\end{pmatrix}
$$
```

**7. Ecuații cu mai mulți pași:**
```markdown
$$
\begin{align}
(x + 1)^2 &= x^2 + 2x + 1 \\
&= x(x + 2) + 1
\end{align}
$$
```

**8. Limite și derivate:**
```markdown
$$
f'(x) = \lim_{h \to 0} \frac{f(x+h) - f(x)}{h}
$$
```

**9. Simboluri matematice comune:**
```markdown
- Infinit: $\infty$
- Aproximativ: $\approx$
- Egal cu: $=$, neegal: $\neq$, mai mic sau egal: $\leq$
- Pentru toți: $\forall$
- Există: $\exists$
- Aparține: $\in$, nu aparține: $\notin$
- Subset: $\subset$, superset: $\supset$
- Intersecție: $\cap$, uniune: $\cup$
- Complement: $\overline{A}$ sau $A^c$
```

#### Resurse și referință

**Sintaxă LaTeX completă:** Consultați [Katex Docs](https://katex.org/docs/supported.html)

**Sfaturi:**
- Folosiți `\,` pentru spațiu ușor (de ex. `\int f(x)\,dx`)
- Folosiți `\\` pentru linie nouă în display equations
- Folosiți `&=` în `align` pentru aliniere verticală

#### Exemple de pagini cu ecuații

Pagina de testare (cu multe exemple):
```
http://localhost:3000/MATEMATICA/test-ecuatii
```

---

### 🖼️ Imagini

| Tip | Sursă | Destinație |
|------|-------|------------|
| Imagini matematică (Sphinx) | `chapters/MATEMATICA/media/` | Referințiate în `.md` ca `![](/media/nume.png)` |
| Imagini informatică | `website/static/assets/` | Referențiate ca `![](/assets/nume.png)` |

**Cum să adăugați o imagine:**

1. Plasați fișierul imagine în folder-ul corespunzător
2. În markdown, referențiați-o:

```markdown
# Pentru imagini din MATEMATICA/media/
![Descriere imagine](/media/figura1.png)

# Pentru imagini din website/static/assets/
![Descriere imagine](/assets/screenshot.png)
```

3. Rulați `./scripts/sync-docs.sh` și reload pagina

**Suport formate:** PNG, JPG, SVG, WebP

După adăugarea imaginilor, rulați `./scripts/sync-docs.sh` și refresh browser.

---

## Build cu Docker (oer-template)

Fluxul original din oer-template folosește Docker + `oe_builder`:

```console
make buildimg    # construiește imaginea Docker (prima dată, ~3 min)
make build       # generează site-ul în .output/oer-mate/
make serve       # http://localhost:8080/oer-mate
```

**Notă:** versiunea curentă a `openedu-builder` + Docusaurus 2.1 poate eșua la `npm run build` din cauza incompatibilității webpack/Node. Build-ul local (`make build-local`) este metoda verificată.

---

## Publicare pe FTP / cPanel (mate10.ro)

### 1. Generați site-ul

Pe calculatorul local:

```console
cd oer-mate
make build-local
```

Rezultatul este folderul **`website/build/`** — conține HTML, CSS, JS și toate asset-urile statice.

### 2. Conectare FTP

În cPanel → **File Manager** sau un client FTP (FileZilla):

- **Host:** `ftp.mate10.ro` sau IP-ul serverului
- **Utilizator / parolă:** contul cPanel
- **Director remote:** de regulă `public_html/` (rădăcina domeniului `mate10.ro`)

### 3. Ce încărcați

Încărcați **conținutul** folderului `website/build/` (nu folderul `build` în sine):

```
website/build/index.html          → public_html/index.html
website/build/MATEMATICA/         → public_html/MATEMATICA/
website/build/INFORMATICA/        → public_html/INFORMATICA/
website/build/assets/             → public_html/assets/
... (toate fișierele și subfolderele)
```

În FileZilla: selectați tot din `build/`, trageți în `public_html/`.

### 4. Configurare domeniu

- Site-ul este configurat pentru **`baseUrl: /`** (rădăcina domeniului).
- Dacă publicați într-un subfolder (ex. `mate10.ro/site/`), editați `website/docusaurus.config.js`:

```javascript
baseUrl: '/site/',
```

Apoi rebuild și re-upload.

### 5. HTTPS

În cPanel → **SSL/TLS** → activați **AutoSSL** sau **Let's Encrypt** pentru `mate10.ro`.

### 6. Actualizări ulterioare

La fiecare modificare de conținut:

1. `make build-local` local
2. Upload FTP doar fișierele modificate (sau tot `build/` pentru simplitate)

### 7. Subdomenii (opțional)

Dacă doriți să păstrați `info.mate10.ro` separat, puteți:

- publica tot site-ul unificat pe `mate10.ro`, sau
- configura redirect 301 de la `info.mate10.ro` către `mate10.ro/INFORMATICA/`

---

## 🖼️ Dimensionarea imaginilor și Favicon

### Image Sizing (dimensionarea imaginilor)

Standard markdown nu suportă dimensionarea directă a imaginilor. În Docusaurus, folosiți **HTML img tag** (recomandat):

#### Metoda 1: HTML img tag (RECOMANDATĂ) ⭐

```markdown
<!-- Dimensiune fixă: 392px -->
<img src="/media/klementinum.jpg" width="392" alt="Klementinum Library" />

<!-- Centrat cu margini -->
<img src="/media/math01.jpg" width="392" alt="Math diagram" 
     style={{display: 'block', margin: '20px auto'}} />

<!-- Responsive (max 500px, se adapteaza la ecran) -->
<img src="/media/earth.jpg" style={{maxWidth: '500px', width: '100%'}} 
     alt="Earth" />
```

#### Dimensiuni Recomandate

| Tip | Dimensiune |
|-----|-----------|
| Iconuri/Logouri | 150-250px |
| Ilustrații mici | **392px** ← Dimensiunea ta preferată |
| Diagrame medii | 600px |
| Figuri complexe | 800px |
| Full-width responsive | `maxWidth: '100%', width: '100%'` |

#### Exemple complete

```markdown
# Manuale

<img src="/media/klementinum.jpg" width="392" 
     alt="Biblioteca Klementinum din Praga"
     style={{display: 'block', margin: '0 auto 20px'}} />

*Descriere imagine...*

## Secțiune cu logo

<img src="/media/logo-MEC-2020.png" width="200" alt="MEC Logo" />
```

### Favicon

**Locație**: `/website/static/infinity-icon.jpg`

**Configurație**: În `website/docusaurus.config.js`:
```javascript
const config = {
  title: 'Mate10.ro - Resurse educaționale',
  favicon: 'infinity-icon.jpg',  // ← favicon
  // ... rest of config
};
```

**Unde se vede**: 
- În tab-ul browser
- În bookmarks
- În istoric
- Uneori în address bar

**Cum să schimbați favicon-ul**:
1. Înlocuiți fișierul `/website/static/infinity-icon.jpg`
2. Actualizați `favicon` în `docusaurus.config.js`
3. Restartați serverul: `npm start`

---

## Conversie RST → Markdown

Conținutul din `source/*.rst` a fost convertit cu **pandoc**:

```console
pandoc source/manuale.rst -f rst -t gfm -o chapters/MATEMATICA/manuale.md
```

Pentru pagini noi RST, repetați conversia și actualizați `config.yaml` + `sidebars.js`.

---

## Licență

Conținut educațional open source.

# Some more context, in English

## 📌 Project Overview
This project unifies two legacy educational websites into a single **Docusaurus (v2.1.0)** platform for **Mate10.ro**:
1. A Sphinx-based Mathematics site (previously in `source/*.rst`).
2. A Jekyll-based Computer Science site (previously in `info/_info/*.md`).

The new unified site is located in the **`oer-mate/`** directory. It uses a custom build pipeline inspired by `oer-template` (Open Education Hub).

## 🏗️ Architecture & Workflow
**CRITICAL:** Do NOT edit markdown files directly inside `oer-mate/website/docs/`. They are auto-generated and overwritten during the build process.

*   **Source Content:** All markdown files must be edited inside `oer-mate/chapters/MATEMATICA/` and `oer-mate/chapters/INFORMATICA/`.
*   **Sync Script:** The script `oer-mate/scripts/sync-docs.sh` copies the content from `chapters/` to `website/docs/` and fixes image paths/links.
*   **Docusaurus App:** The actual Docusaurus application lives inside `oer-mate/website/`.
*   **Configuration:** The sidebar and navigation are controlled by `oer-mate/website/sidebars.js` and `oer-mate/config.yaml`.

## ✅ Work Completed in This Session
1.  **Scaffolding:** Created the `oer-mate` directory with Docusaurus, `Makefile`, `.gitignore`, and `sync-docs.sh`.
2.  **Content Migration:** 
    *   Converted all Math `.rst` files to GitHub Flavored Markdown using `pandoc`.
    *   Ported all CS `.md` files, adapting the Jekyll frontmatter to Docusaurus format.
3.  **Build Fixes:** 
    *   Removed all broken image references (`<img>`, `<figure>`, `![]()`) from the markdown files because the raw image assets were not migrated yet. This allows the build to pass successfully.
    *   Fixed broken internal links and JSX syntax errors in markdown files.
4.  **New Content:** Aggregated a new page specifically for High School TVR video lessons (`telescoala-liceu.md`).
5.  **Local Build Pipeline:** Updated the `Makefile` to support `make build-local` and `make serve-local` using local Node.js, bypassing the legacy Docker `oe_builder` which had Webpack/Node version conflicts.

## ⚠️ Known Issues & Next Steps
1.  **Missing Images:** Images from the old sites were not ported. When the raw images are recovered:
    *   Math images go to: `oer-mate/chapters/MATEMATICA/media/`
    *   CS images go to: `oer-mate/website/static/assets/`
    *   Once added, the image tags (`![]()`) need to be re-added to the markdown files.
2.  **Docusaurus Version:** The build terminal will show an update warning (`2.1.0 → 3.10.1`). **Ignore this for now.** Upgrading to 3.x requires migrating to MDX v3 and updating React, which might break the current stable build. Stick to `v2.1.0`.

***

# 🚀 How to Run the Website Locally

To develop, build, and serve the website on your local machine, follow these steps:

### Prerequisites
Make sure you have **Node.js** installed (versions **16 or 18** are highly recommended; Node 24+ may cause Webpack errors with Docusaurus 2.1).

### Step 1: Build the site
Open your terminal, navigate to the `oer-mate` directory, and run the local build command. This will sync the documents, install NPM dependencies, and build the static files.

```bash
cd oer-mate
make build-local
```

### Step 2: Serve the site
Once the build is complete, start the local development server:

```bash
make serve-local
```
*   The site will be available in your browser at: **http://localhost:3000**

### Step 3: Development Workflow (Live Reload)
If you want to edit files and see changes in real-time without running `make build-local` every time:

1. Open a terminal and run the sync script whenever you change a file in `chapters/`:
   ```bash
   cd oer-mate
   ./scripts/sync-docs.sh
   ```
2. In a separate terminal, start the Docusaurus development server:
   ```bash
   cd oer-mate/website
   npm start
   ```

