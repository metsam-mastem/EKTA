import type { Domain, DomainId } from "./types";

export const domains: Domain[] = [
  { id: "language", label: "زبان و ریشه‌شناسی", english: "Linguistics & Etymology", description: "واژه، معنا، نشانه و سیر تاریخی", index: "01" },
  { id: "philosophy", label: "فلسفه و معرفت‌شناسی", english: "Philosophy & Epistemology", description: "معرفت، معنا، معیار و توجیه", index: "02" },
  { id: "mathematics", label: "ریاضیات و آمار", english: "Mathematics & Statistics", description: "ساختارهای کمی و نمایش", index: "03" },
  { id: "computing", label: "رایانش و اطلاعات", english: "Computer Science & Information", description: "داده، کد، گراف و معماری اطلاعات", index: "04" },
  { id: "systems", label: "سیستم‌ها و مهندسی", english: "Systems & Engineering", description: "فرایند، کنترل، جریان و ساخت", index: "05" },
  { id: "design", label: "هنر و طراحی", english: "Art & Design", description: "صورت، تجربه، صنعت‌گرایی و زیبایی", index: "06" },
  { id: "cognition", label: "شناخت و علوم اعصاب", english: "Cognition & Neuroscience", description: "ذهن، مغز، یادگیری و درک", index: "07" },
  { id: "history", label: "تاریخ و فرهنگ مادی", english: "History & Material Culture", description: "متن، ابزار، اثر و زمینه تاریخی", index: "08" },
];

export const domainById = new Map(domains.map((domain) => [domain.id, domain]));
export const domainLabel = (id: DomainId) => domainById.get(id)?.label ?? id;