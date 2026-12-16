export function BrandMark({ size = 32 }: { size?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 40 40" fill="none" aria-hidden="true">
      <rect x="0.5" y="0.5" width="39" height="39" stroke="currentColor" />
      <path d="M10 29V11H23.5C28 11 30 13.2 30 17C30 20.8 28 23 23.5 23H10M18 23L29 30" stroke="currentColor" strokeWidth="1.5" />
      <circle cx="10" cy="11" r="2" fill="currentColor" />
      <circle cx="29" cy="30" r="2" fill="currentColor" />
    </svg>
  );
}

export function Wordmark({ compact = false }: { compact?: boolean }) {
  return (
    <span className="wordmark">
      <BrandMark size={compact ? 28 : 34} />
      <span className="wordmark-type"><b>پارسه</b>{!compact && <small>PARSEH</small>}</span>
    </span>
  );
}