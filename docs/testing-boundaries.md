# Static-analysis coverage boundaries

Dynamic GitHub Actions expressions are not evaluated. See the unsupported syntax policy for the exact behavior of dynamic dependency references, matrix expressions, malformed job structures, and remote reusable workflows. Tests should lock down the documented boundary without implying that ignored syntax has been proven safe.
