import "./globals.css"

export const metadata = {
    title: "Finances",
    description: "Personal financial tracking",
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
    return (
        <html lang="en">
            <body>{children}</body>
        </html>
    )
}
