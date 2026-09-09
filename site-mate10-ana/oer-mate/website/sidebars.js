// @ts-check
/** @type {import('@docusaurus/plugin-content-docs').SidebarsConfig} */
const sidebars = {
  sidebar: [
    {
      type: 'doc',
      id: 'README',
      label: 'Acasă',
    },    {
      type: 'category',
      label: 'MATEMATICA',
      link: {
        type: 'generated-index',
        title: 'MATEMATICA',
        slug: '/MATEMATICA/',
      },
      items: [
        {
          type: 'doc',
          id: 'MATEMATICA/manuale',
          label: 'Manuale',
        },
        {
          type: 'doc',
          id: 'MATEMATICA/materiale-58',
          label: 'Gimnaziu: Lecții',
        },
        {
          type: 'doc',
          id: 'MATEMATICA/telescoala',
          label: 'Teleșcoala TVR',
        },
        {
          type: 'doc',
          id: 'MATEMATICA/telescoala-liceu',
          label: 'Liceu - Lecții matematică',
        },
        {
          type: 'doc',
          id: 'MATEMATICA/khan',
          label: 'Khan Academy',
        },
        {
          type: 'doc',
          id: 'MATEMATICA/rezvexamen',
          label: 'Rezolvare teste antrenament',
        },
        {
          type: 'category',
          label: 'Teste antrenament MI',
          link: {
            type: 'doc',
            id: 'MATEMATICA/rezvexamen',
          },
          items: [
            { type: 'doc', id: 'MATEMATICA/saptamana-1', label: 'Săptămâna 1' },
            { type: 'doc', id: 'MATEMATICA/saptamana-2', label: 'Săptămâna 2' },
            { type: 'doc', id: 'MATEMATICA/saptamana-3', label: 'Săptămâna 3' },
            { type: 'doc', id: 'MATEMATICA/saptamana-4', label: 'Săptămâna 4' },
            { type: 'doc', id: 'MATEMATICA/saptamana-5', label: 'Săptămâna 5' },
            { type: 'doc', id: 'MATEMATICA/saptamana-6', label: 'Săptămâna 6' },
            { type: 'doc', id: 'MATEMATICA/saptamana-7', label: 'Săptămâna 7' },
            { type: 'doc', id: 'MATEMATICA/saptamana-8', label: 'Săptămâna 8' },
            { type: 'doc', id: 'MATEMATICA/saptamana-9', label: 'Săptămâna 9' },
            { type: 'doc', id: 'MATEMATICA/saptamana-10', label: 'Săptămâna 10' },
            { type: 'doc', id: 'MATEMATICA/saptamana-11', label: 'Săptămâna 11' },
            { type: 'doc', id: 'MATEMATICA/saptamana-12', label: 'Săptămâna 12' },
            { type: 'doc', id: 'MATEMATICA/saptamana-13', label: 'Săptămâna 13' },
            { type: 'doc', id: 'MATEMATICA/saptamana-14', label: 'Săptămâna 14' },
            { type: 'doc', id: 'MATEMATICA/saptamana-15', label: 'Săptămâna 15' },
            { type: 'doc', id: 'MATEMATICA/saptamana-16', label: 'Săptămâna 16' },
            { type: 'doc', id: 'MATEMATICA/saptamana-17', label: 'Săptămâna 17' },
            { type: 'doc', id: 'MATEMATICA/saptamana-18', label: 'Săptămâna 18' },
            { type: 'doc', id: 'MATEMATICA/saptamana-19', label: 'Săptămâna 19' },
          ],
        },
        {
          type: 'doc',
          id: 'MATEMATICA/programe',
          label: 'Programe școlare',
        },
        {
          type: 'category',
          label: 'Bacalaureat 2030',
          link: {
            type: 'doc',
            id: 'MATEMATICA/programe',
          },
          items: [
            { type: 'doc', id: 'MATEMATICA/programe-bac-2030/mat-p1', label: 'MAT_P1 — Mate-info' },
            { type: 'doc', id: 'MATEMATICA/programe-bac-2030/mat-p2', label: 'MAT_P2 — Științe naturii' },
            { type: 'doc', id: 'MATEMATICA/programe-bac-2030/mat-p3', label: 'MAT_P3 — Tehnic' },
            { type: 'doc', id: 'MATEMATICA/programe-bac-2030/mat-p4', label: 'MAT_P4 — Resurse naturale' },
            { type: 'doc', id: 'MATEMATICA/programe-bac-2030/mat-p5', label: 'MAT_P5 — Servicii I' },
            { type: 'doc', id: 'MATEMATICA/programe-bac-2030/mat-p6', label: 'MAT_P6 — Servicii II' },
            { type: 'doc', id: 'MATEMATICA/programe-bac-2030/mat-p7', label: 'MAT_P7 — Mate-info militar' },
            { type: 'doc', id: 'MATEMATICA/programe-bac-2030/mat-p8', label: 'MAT_P8 — Proba F' },
          ],
        },
        {
          type: 'doc',
          id: 'MATEMATICA/bacalaureat',
          label: 'Bacalaureat',
        },
        {
          type: 'doc',
          id: 'MATEMATICA/subiecte',
          label: 'Admitere Politehnica',
        },
        {
          type: 'doc',
          id: 'MATEMATICA/plan-recapitulare-x',
          label: 'Plan Recapitulare',
        },
        {
          type: 'doc',
          id: 'MATEMATICA/test-ecuatii',
          label: 'Test Ecuații KaTeX',
        },

      ],
    },
    {
      type: 'category',
      label: 'INFORMATICA',
      link: {
        type: 'generated-index',
        title: 'INFORMATICA',
        slug: '/INFORMATICA/',
      },
      items: [
        {
          type: 'doc',
          id: 'INFORMATICA/manuale',
          label: 'Manuale Informatica',
        },
        {
          type: 'doc',
          id: 'INFORMATICA/programa',
          label: 'Programa examen',
        },
        {
          type: 'doc',
          id: 'INFORMATICA/cap1C',
          label: 'C++ Basics',
        },
        {
          type: 'doc',
          id: 'INFORMATICA/patterns',
          label: 'Design patterns',
        },
        {
          type: 'doc',
          id: 'INFORMATICA/vscode',
          label: 'Visual Studio Code',
        },
        {
          type: 'doc',
          id: 'INFORMATICA/vectori',
          label: 'Vectori',
        },
        {
          type: 'doc',
          id: 'INFORMATICA/pointeri',
          label: 'Pointeri',
        },
        {
          type: 'doc',
          id: 'INFORMATICA/functii',
          label: 'Functii',
        },
        {
          type: 'doc',
          id: 'INFORMATICA/functii_recursive',
          label: 'Functii recursive',
        },
        {
          type: 'doc',
          id: 'INFORMATICA/liste-stive-cozi',
          label: 'Liste, stive, cozi',
        },
        {
          type: 'doc',
          id: 'INFORMATICA/fisiereC',
          label: 'Lucru cu fișiere',
        },
        {
          type: 'doc',
          id: 'INFORMATICA/rezv-subj',
          label: 'Rezolvări subiecte',
        },
        {
          type: 'doc',
          id: 'INFORMATICA/enable-gpu-chrome',
          label: 'Enable GPU in Chrome',
        },

      ],
    },

  ],
};

module.exports = sidebars;