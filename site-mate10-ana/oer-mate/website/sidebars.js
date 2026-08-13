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
          id: 'MATEMATICA/materiale-912',
          label: 'Liceu: Lecții',
        },
        {
          type: 'doc',
          id: 'MATEMATICA/telescoala',
          label: 'Teleșcoala TVR',
        },
        {
          type: 'doc',
          id: 'MATEMATICA/telescoala-liceu',
          label: 'Teleșcoala TVR - Liceu',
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
          type: 'doc',
          id: 'MATEMATICA/programe',
          label: 'Programe școlare',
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
          label: 'Plan Recapitulare Clasa X',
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