export default function DarkModeToggle({ theme, onToggle }) { return <button className="theme-toggle" onClick={onToggle}>{theme === 'dark' ? 'Light mode' : 'Dark mode'}</button>; }
