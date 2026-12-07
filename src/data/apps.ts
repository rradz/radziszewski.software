export interface App {
	slug: string;
	name: string;
	// The App Store subtitle: what it is, for whom.
	subtitle: string;
	// Set once the app is live on the App Store.
	appStoreUrl?: string;
}

export const apps: App[] = [
	{
		slug: 'watch-setter',
		name: 'Watch Setter',
		subtitle: 'For mechanical watch owners',
		appStoreUrl: 'https://apps.apple.com/app/id6825334623',
	},
	{
		slug: 'string-setter',
		name: 'String Setter',
		subtitle: 'Guitar tuner for beginners',
		appStoreUrl: 'https://apps.apple.com/app/id6828038013',
	},
	{
		slug: 'adding-calculator',
		name: 'Adding Calculator',
		subtitle: 'Budget calculator for shoppers',
		appStoreUrl: 'https://apps.apple.com/app/id6829219563',
	},
	{
		slug: 'bare-page',
		name: 'Bare Page',
		subtitle: 'Notepad for busy people',
		appStoreUrl: 'https://apps.apple.com/app/id6831972919',
	},
	{
		slug: 'timer-rack',
		name: 'Timer Rack',
		subtitle: 'Kitchen timers for home cooks',
		appStoreUrl: 'https://apps.apple.com/app/id6832728003',
	},
];
