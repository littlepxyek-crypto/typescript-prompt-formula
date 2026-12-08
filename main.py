import os

TEXT = (
    "You are a senior TypeScript engineer. Build [APP]: [FEATURES] on "
    "[STACK]. NON-NEGOTIABLE: tsconfig strict; no any, no as-casts, no "
    "@ts-ignore or @ts-expect-error, no non-null assertions; errors as "
    "Result<T,E>, never thrown across module boundaries; every input "
    "zod-validated at runtime; every public function typed and covered "
    "by a Vitest test, coverage >=85%; no console.log in src. WORK: "
    "1) plan the files first 2) write the code 3) run the gates 4) fix "
    "and rerun until all green 5) hostile self-review: name 3 ways it "
    "could break and fix each. GATES, all must pass: npm run typecheck "
    "&& npm run lint && npm run test && npm run build. PROOF BEFORE "
    "SHIPPED: paste a table with the 4 gate outputs and the coverage "
    "number; any red gate or missing proof = NOT SHIPPED. Variants: "
    "[API], [UI] or [CLI] swap only the stack line."
)


def main():
    if not 1 <= len(TEXT) <= 1000:
        raise ValueError("entry text outside the 1-1000 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
