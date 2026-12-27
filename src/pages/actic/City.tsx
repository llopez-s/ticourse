/** An original, purely decorative cityscape. All navigation is ordinary HTML. */
export default function City() {
  return (
    <svg className="ac-city" viewBox="0 0 442 274" aria-hidden="true" focusable="false">
      <defs>
        <linearGradient id="ac-sky" x2="0" y2="1">
          <stop stopColor="#0d2942" />
          <stop offset="1" stopColor="#196072" />
        </linearGradient>
        <linearGradient id="ac-sun" x2=".2" y2=".9">
          <stop stopColor="#ffdc96" />
          <stop offset="1" stopColor="#fe806c" />
        </linearGradient>
        <pattern id="ac-windows" width="13" height="14" patternUnits="userSpaceOnUse">
          <rect x="3" y="3" width="6" height="8" rx=".8" fill="#56a8ab" />
        </pattern>
        <pattern id="ac-light" width="13" height="16" patternUnits="userSpaceOnUse">
          <path stroke="#ffd99f" strokeWidth="5" d="M7 3v8" />
        </pattern>
        <clipPath id="ac-horizon">
          <path d="M0 250Q25 144 124 69T442 18V275H0Z" />
        </clipPath>
      </defs>
      <g clipPath="url(#ac-horizon)">
        <path d="M0 0H442V274H0Z" fill="url(#ac-sky)" />
        <circle cx="302" cy="111" r="96" fill="none" stroke="#8bd0d5" strokeDasharray="2 7" />
        <circle cx="302" cy="111" r="71" fill="url(#ac-sun)" />
        <path d="M300 75h62l12-6h49M112 92h98l10 5h56M325 109h69" fill="none" stroke="#ffe0bd" strokeWidth="1.5" />
        <path fill="#185065" d="M0 160l64-25 41 2 75-38 60 41 33-10 33 9 115-47 21 6v176H0Z" />
        <g fill="#14374d">
          {[
            [28, 161, 49],
            [89, 133, 30],
            [119, 147, 49],
            [167, 79, 31],
            [204, 119, 30],
            [231, 102, 24],
            [255, 109, 17],
            [270, 97, 11],
            [288, 125, 43],
            [328, 135, 53],
            [385, 57, 38],
            [420, 103, 23],
          ].map(([x, y, w]) => (
            <g key={x}>
              <path d={'M' + x + ' 235V' + y + 'h' + w + 'V235Z'} />
              <rect x={x + 2} y={y + 4} width={w - 6} height={229 - y} opacity=".42" fill="url(#ac-windows)" />
            </g>
          ))}
          <path d="M385 57l20-13 18 13ZM167 79l15-9 16 9Z" />
          <path d="M404 44V23m-222 48V56" stroke="#5aa9aa" strokeWidth="2" />
        </g>
        <g strokeLinejoin="round" stroke="#0a2337" strokeWidth="2">
          <path fill="#178c94" d="M310 128l52-17 42 17v115h-94Z" />
          <path fill="#0c3f52" d="M362 112l43 16v115h-43Z" />
          <path fill="url(#ac-light)" stroke="none" d="M322 135l30-8v99h-30Z" />
          <path fill="url(#ac-windows)" stroke="none" d="M369 126l32 10v87h-32Z" />
          <path fill="#225065" d="M73 174V128l47-18 25 12v118H73Z" />
          <path fill="url(#ac-windows)" d="M73 131l48-17v106H73Z" />
          <path fill="#0b293f" d="M121 114l24 10v119h-24Z" />
          <path fill="#309298" d="M118 158l109-42 96 40v78H118Z" />
          <path fill="#a2e3cd" d="M110 158l115-52 82 52ZM107 158h204v9H107Z" />
          <path fill="#144358" d="M135 152l89-36 61 36Z" />
          <circle cx="219" cy="137" r="9" fill="#ffbd83" />
          <path fill="#0d3046" d="M121 167h177v63H121Z" />
          {[129, 158, 187, 216, 245, 274].map((x) => (
            <g key={x}>
              <path d={'M' + x + ' 220v-32a9 9 0 0 1 18 0v32Z'} fill="#ffcb8b" />
              <path d={'M' + (x + 9) + ' 179v41m-9-24h18'} stroke="#933f41" />
              <rect x={x - 5} y="168" width="6" height="55" fill="#55b5ae" />
            </g>
          ))}
          <path fill="#2c7581" d="M111 221h191v6H111Zm-7 6h203v6H104Z" />
        </g>
        <g fill="#0b263e">
          {[64, 90, 322, 386, 415].map((x, i) => (
            <g key={x} transform={'translate(' + x + ' 225)'}>
              <ellipse cy={-20 - i * 2} rx={14 + i} ry={23 + i * 3} />
              <path d="M0-29V15m0-23 9-11" stroke="#3b8189" strokeWidth="3" />
            </g>
          ))}
        </g>
        <path d="M0 219L78 230l122 5 242-9v50H0Z" fill="#0b2137" />
        <path d="M-5 245h222l124 9h110M56 259h91m13 0h44m150 7h72" fill="none" stroke="#438392" strokeWidth="2" />
        <g fill="#ff996d" stroke="#0c2437" strokeWidth="2">
          <rect x="230" y="221" width="112" height="34" rx="8" />
          <rect x="235" y="226" width="101" height="19" rx="4" fill="#103b4d" />
          <path d="M249 226v19m14-19v19m12-19v19m25-19v19m12-19v19m13-19v19" stroke="#f09a6d" />
          <rect x="279" y="227" width="16" height="27" fill="#ffc783" />
          <circle fill="#0b263e" cx="249" cy="255" r="5" />
          <circle fill="#0b263e" cx="321" cy="255" r="5" />
        </g>
      </g>
      <g fill="#99f6e4">
        {[
          [74, 104],
          [128, 54],
          [206, 26],
          [388, 30],
          [152, 34],
          [202, 70],
          [89, 82],
        ].map(([x, y]) => (
          <path key={x} d={'M' + x + ' ' + y + 'l1-4 1 4 4 1-4 1-1 4-1-4-4-1Z'} />
        ))}
      </g>
    </svg>
  );
}
