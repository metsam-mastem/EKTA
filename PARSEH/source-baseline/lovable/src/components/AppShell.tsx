import { useEffect, useState, type ReactNode } from "react";
import { Link, useRouterState } from "@tanstack/react-router";
import { Menu, X } from "lucide-react";
import { Wordmark } from "./Brand";
import { GlobalSearch } from "./GlobalSearch";

const navigation = [
  { to: "/", label: "نمای کلی", english: "Overview" },
  { to: "/atlas", label: "اطلس مفاهیم", english: "Concept Atlas" },
  { to: "/graph", label: "گراف دانش", english: "Knowledge Graph" },
  { to: "/flashcards", label: "فلش‌کارت‌ها", english: "Flashcards" },
  { to: "/taxonomy", label: "رده‌بندی", english: "Taxonomy" },
  { to: "/manifesto", label: "مانیفست", english: "Manifesto" },
  { to: "/sources", label: "منابع و روش", english: "Sources & Method" },
] as const;

export function AppShell({ children }: { children: ReactNode }) {
  const pathname = useRouterState({ select: (state) => state.location.pathname });
  const [menuOpen, setMenuOpen] = useState(false);
  useEffect(() => setMenuOpen(false), [pathname]);

  return (
    <div className="app-shell">
      <a className="skip-link" href="#main-content">پرش به محتوا</a>
      <header className="site-header">
        <Link to="/" className="brand-link" aria-label="پارسه، نمای کلی"><Wordmark /></Link>
        <GlobalSearch />
        <button className="mobile-menu-button icon-button" onClick={() => setMenuOpen((value) => !value)} aria-expanded={menuOpen} aria-label={menuOpen ? "بستن فهرست" : "بازکردن فهرست"}>{menuOpen ? <X size={20} /> : <Menu size={20} />}</button>
      </header>
      <div className="workspace-shell">
        <aside className={`sidebar ${menuOpen ? "sidebar-open" : ""}`}>
          <nav aria-label="ناوبری اصلی">
            <div className="nav-caption">فضای کاری <span>WORKBENCH</span></div>
            {navigation.map((item, index) => {
              const active = item.to === "/" ? pathname === "/" : pathname.startsWith(item.to);
              return <Link key={item.to} to={item.to} className={`nav-link ${active ? "nav-active" : ""}`} aria-current={active ? "page" : undefined}>
                <span className="nav-number">{String(index + 1).padStart(2, "0")}</span><span>{item.label}</span>
              </Link>;
            })}
          </nav>
          <div className="sidebar-note"><span className="status-dot" />نسخه محلی · بدون حساب کاربری<p>دانش، پیوندها و مطالعه شما<br />بر روی همین دستگاه.</p></div>
        </aside>
        {menuOpen && <button className="mobile-nav-scrim" aria-label="بستن فهرست" onClick={() => setMenuOpen(false)} />}
        <main id="main-content" className="main-content">{children}</main>
      </div>
    </div>
  );
}