

## Answer

```
Part D. Each counter remembers its own current value (and its step), which live in a closure that survives after make_counter returns. Every call to make_counter creates a fresh set of those variables, so each returned function is bound to its own separate copy. That is why updating one counter's current with nonlocal never changes the other's.
```