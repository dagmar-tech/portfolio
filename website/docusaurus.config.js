// @ts-check

import {themes as prismThemes} from 'prism-react-renderer';

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: 'Dagmar Mikmekova | Technical Portfolio',
  tagline: 'Technical problem-solving, documentation and automation',

  future: {
    v4: true,
  },

  url: 'https://dagmar-tech.github.io',
  baseUrl: '/portfolio/',

  organizationName: 'dagmar-tech',
  projectName: 'portfolio',

  onBrokenLinks: 'throw',

  i18n: {
    defaultLocale: 'en',
    locales: ['en'],
  },

  presets: [
    [
      'classic',
      {
        docs: {
          path: '..',
          include: [
            'tutorials/releasing-a-versioned-phrasebook-package.md',
            'projects/outdated-reference-finder/README.md',
            'projects/grafana-fundamentals-tutorial-review/README.md',
            'projects/docs-release-pipeline/README.md',
            'projects/troubleshooting-unexpected-search-results/README.md',
            'projects/troubleshooting-unexpected-search-results/instructional-design-rationale.md',
            'projects/persona-demo-lucia.md',
            'projects/product-education-pulse/README.md',
          ],
          sidebarPath: './sidebars.js',
        },

        blog: false,

        theme: {
          customCss: './src/css/custom.css',
        },
      },
    ],
  ],

  themeConfig: {
    colorMode: {
      respectPrefersColorScheme: true,
    },

    navbar: {
      title: 'Dagmar Mikmekova | Technical Portfolio',
      items: [
        {
          type: 'docSidebar',
          sidebarId: 'portfolioSidebar',
          position: 'left',
          label: 'Samples',
        },
        {
          href: 'https://github.com/dagmar-tech/portfolio',
          label: 'GitHub',
          position: 'right',
        },
      ],
    },

    footer: {
      style: 'dark',
      links: [
        {
          title: 'Portfolio',
          items: [
            {
              label: 'GitHub repository',
              href: 'https://github.com/dagmar-tech/portfolio',
            },
          ],
        },
      ],
      copyright: `Copyright © ${new Date().getFullYear()} Dagmar Mikmekova.`,
    },

    prism: {
      theme: prismThemes.github,
      darkTheme: prismThemes.dracula,
    },
  },
};

export default config;
