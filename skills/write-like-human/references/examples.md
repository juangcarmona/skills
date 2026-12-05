# Worked editorial revisions

These original examples illustrate supported edits and deliberate retention. They are not mandatory reference outputs.

## Remove a repeated conclusion

Source: “The retry check caught the missing final exception. This is an important reminder of the crucial importance of testing failure paths.”

Revision: “The retry check caught the missing final exception, showing why failure-path tests matter.”

The revision retains the observation and its stated lesson without repeating the emphasis. It does not claim that every delivery failure is now covered.

## Join a connected thought

Source: “We tried the new index. The test query was faster. Writes took longer. We have not measured production traffic.”

Revision: “The test query was faster with the new index, but writes took longer. We have not measured production traffic.”

The related measurements remain in contrast, and the production-evidence limitation remains explicit. Do not replace this with a claim that the index improves production performance.

## Keep uncertainty and technical vocabulary

Source: “Creo que el workflow podría estar reintentando mensajes que el consumer ya procesó. Todavía no hemos confirmado si la operación es idempotente.”

Revision: “Creo que el workflow podría reintentar mensajes que el consumer ya procesó. Todavía no hemos confirmado si la operación es idempotente.”

The small edit is sufficient. The hypothesis, missing confirmation, source language, and technical terms remain. “El consumer duplica operaciones” would assert an unproven cause and a different behavior.

## Preserve precise text

Source: “Restart the worker only if the backup succeeds.”

An unchanged result is appropriate for a technical instruction. Replacing it with a casual unconditional command would lose the necessary condition.

## Match voice without inventing a life

Voice sample: “I tend to start with the smallest example I can inspect. I trust it more once I have seen how it fails.”

Draft facts: “The team added an exhaustion test. It fails on the previous retry implementation and passes on the fix.”

Suitable revision: “The team added an exhaustion test that fails on the previous retry implementation and passes on the fix.”

Keep the concrete observation and a restrained voice. The sample does not authorize “I learned this after losing a customer” or any claim that the writer personally ran the test.

## Preserve protected material

When revising the prose around `tool --dry-run`, a quoted requirement, or a linked source, preserve the command, quoted wording, and link destination. Alter the surrounding explanation if useful. If the requested change concerns the protected material itself, verify that change against its contract instead of treating it as stylistic editing.
