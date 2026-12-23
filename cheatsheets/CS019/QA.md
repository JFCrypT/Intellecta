# CS019 — Lean 4 | revisión v1.0

Estado: candidata validada técnicamente, pendiente de aprobación visual expresa. No publicada.

## Fuentes primarias (23/12/2026)
- [Theorem Proving in Lean 4 — Introduction](https://lean-lang.org/theorem_proving_in_lean4/Introduction/): programación, teoría de tipos dependientes y formalización.
- [Propositions and Proofs](https://lean-lang.org/theorem_proving_in_lean4/Propositions-and-Proofs/): proposiciones como tipos y pruebas como términos.
- [Tactics](https://lean-lang.org/theorem_proving_in_lean4/Tactics/) e [Inductive Types](https://lean-lang.org/theorem_proving_in_lean4/Inductive-Types/): rfl, exact, rw, intro e inducción. Se redactaron ejemplos didácticos propios.
- [Interacting with Lean](https://lean-lang.org/theorem_proving_in_lean4/Interacting-with-Lean/): #check, #eval y salidas.
- [Validating a Lean Proof](https://lean-lang.org/doc/reference/latest/ValidatingProofs/) y [Axioms and Computation](https://lean-lang.org/theorem_proving_in_lean4/Axioms-and-Computation/): kernel, axiomas, límites, sorryAx.
- [Instalación](https://lean-lang.org/install/) y [Mathlib](https://leanprover-community.github.io/): entorno gratuito y biblioteca comunitaria.

## Prueba nativa
Lean 4.37.1 x86_64 Linux, versión estable del 17/12, commit 6be762c4573d467cf3159beda61a8e74cc269a36. Distribución oficial https://github.com/leanprover/lean4/releases/tag/v4.37.1, ejecutada en infraestructura cloud sin gasto.
Ejecutar `LEAN=/ruta/lean bash verificar.sh`. Registro íntegro en QA_LEAN.txt.
- Dos evaluaciones: 25 y 144; #check coincide.
- Cinco teoremas de la ficha verificados y sin dependencias de axiomas adicionales según #print axioms.
- Sexto control (simp sobre n+0=n): verifica y declara propext, axioma estándar; no es un hueco de demostración.
- Control negativo falso 2+3=6 con rfl: código de salida no cero, error registrado.
- Control negativo sorry: Lean emite advertencia, #print axioms muestra sorryAx; no se considera una prueba.
- La demostración por inducción fue ejecutada tal como se ve, incluida la continuación de línea después del tipo. No se importó Mathlib ni se comprobó un proyecto ajeno de Navier–Stokes. No se equipara verificación sintáctica con corrección del modelo matemático.

## QA visual
7 PNG RGB 1080×1350, plantilla vigente, logo original (blob 85dcd34ee614df475ce71420961b90eb7650cf49); Inter y DejaVu Sans Mono. Dos renders consecutivos coinciden byte a byte por SHA256. Inspección visual: se corrigieron glifos faltantes en texto Inter; símbolos Lean se dibujan con la fuente monoespaciada. Identidad, código y salida diferenciados; contraste y legibilidad móvil revisados. El PDF de siete páginas es solo para revisión privada.
Los PNG, PDF y ZIP no se suben al repo. El manifiesto fija el corte presentado a José. No publicar hasta su aprobación visual.
