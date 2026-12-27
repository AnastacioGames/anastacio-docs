// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import { modulos, types } from './sidebar-api.mjs';

// GitHub Pages: https://<usuario>.github.io/<repositorio>/
// Troque SITE/BASE se o repositório ou o usuário tiverem outro nome.
const SITE = 'https://anastaciogames.github.io';
const BASE = '/anastacio-docs';

export default defineConfig({
	site: SITE,
	base: BASE,
	redirects: { '/exportar/rangearmor': `${BASE}/exportar/desktop/`, '/en/exportar/rangearmor': `${BASE}/en/exportar/desktop/`, '/es/exportar/rangearmor': `${BASE}/es/exportar/desktop/`, '/ru/exportar/rangearmor': `${BASE}/ru/exportar/desktop/` },
	integrations: [
		starlight({
			title: 'Anastacio Engine',
			description: 'Documentação da API Python da Anastacio Engine',
			logo: { src: './src/assets/cubo.webp', alt: '' },
			favicon: '/favicon.png',
			head: [{ tag: 'script', attrs: { src: `${BASE}/codigo-recolhido.js?v=4`, defer: true } }],
			defaultLocale: 'root',
			locales: {
				root: { label: 'Português', lang: 'pt-BR' },
				en: { label: 'English', lang: 'en' },
				es: { label: 'Español', lang: 'es' },
				ru: { label: 'Русский', lang: 'ru' },
			},
			customCss: ['./src/styles/anastacio.css', './src/styles/por-dentro.css', './src/styles/historico.css'],
			components: { Header: './src/components/Header.astro' },
			social: [{ icon: 'github', label: 'GitHub', href: 'https://github.com/AnastacioGames' }],
			sidebar: [
				{ label: 'Começar', translations: { en: 'Getting started', es: 'Empezar', ru: 'Начало работы' }, items: ['guias/tutoriais', 'guias/primeiro-script', 'guias/range-e-bge'] },
				{
					label: 'Exportar o jogo',
					translations: { en: 'Exporting the game', es: 'Exportar el juego', ru: 'Экспорт игры' },
					items: ['exportar/visao-geral', 'exportar/desktop', 'exportar/web', 'exportar/android'],
				},
				{ label: 'Editor de vídeo', badge: { text: 'Novo', variant: 'tip' }, translations: { en: 'Video editor', es: 'Editor de vídeo', ru: 'Видеоредактор' }, items: ['video/comecar', 'video/imagem-e-texto', 'video/audio', 'video/ia'] },
				{
					label: 'Recursos',
					translations: { en: 'Features', es: 'Recursos', ru: 'Возможности' },
					items: ['guias/receitas', 'guias/clima', 'guias/agua', 'guias/volumetric-lighting', 'guias/camera-fx', 'guias/load-mode', 'guias/game-library', 'guias/veiculos', 'guias/multiplayer', 'guias/idiomas', 'guias/smart-components', 'guias/ui-tree', 'guias/performance', 'guias/microfone', 'guias/rec-play', 'guias/personagem-fuse', 'guias/minimap', 'guias/box-impostor', 'guias/texturas-dds', 'guias/editor-externo', 'guias/color-grading', 'guias/grama', 'guias/fisica', 'guias/transicoes', 'guias/retrorreflexao'],
				},
				{ label: 'Por dentro da engine', translations: { en: 'Inside the engine', es: 'Por dentro del motor', ru: 'Устройство движка' }, items: ['por-dentro', 'por-dentro/repositorio', 'por-dentro/editor-para-jogo', 'por-dentro/modulos', 'por-dentro/frame', 'por-dentro/plataformas'] },
				{ label: 'Módulos', translations: { en: 'Modules', es: 'Módulos', ru: 'Модули' }, items: [{ label: '⬇ API .md (English)', link: 'https://anastaciogames.github.io/anastacio-docs/anastacio-api-en.md', attrs: { download: '' } }, { label: '⬇ API .md (Português)', link: 'https://anastaciogames.github.io/anastacio-docs/anastacio-api-pt.md', attrs: { download: '' } }, ...modulos] },
				{ label: 'Range.types', collapsed: true, items: types },
				{ label: 'Projeto', translations: { en: 'Project', es: 'Proyecto', ru: 'Проект' }, items: ['sobre', 'historico', 'situacao-da-doc'] },
			],
		}),
	],
});
