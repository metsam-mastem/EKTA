import type { ReactNode } from "react";

export function PageHeader({ eyebrow, title, english, description, actions }: { eyebrow: string; title: string; english?: string; description: string; actions?: ReactNode }) {
  return (
    <header className="page-heading">
      <div>
        <div className="eyebrow"><span className="eyebrow-line" />{eyebrow}</div>
        <h1>{title}{english && <span className="title-english">{english}</span>}</h1>
        <p>{description}</p>
      </div>
      {actions && <div className="page-actions">{actions}</div>}
    </header>
  );
}