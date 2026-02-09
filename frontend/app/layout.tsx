"use client";

import QueryProvider from "@/components/QueryProvider";
import "./global.css";

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className="bg-gray-100 min-h-screen">
        <div className="max-w-screen-xl mx-auto p-4 sm:p-6">
          <QueryProvider>{children}</QueryProvider>
        </div>
      </body>
    </html>
  );
}
