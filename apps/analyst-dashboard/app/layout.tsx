import './globals.css';
export const metadata = { title: 'MalAPKSniffer', description: 'Android APK security analysis dashboard' };
export default function RootLayout({ children }: { children: React.ReactNode }) {
  return <html lang="en"><body>{children}</body></html>;
}
