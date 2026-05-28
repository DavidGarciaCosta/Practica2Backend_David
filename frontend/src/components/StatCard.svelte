<svelte:options runes={true} />

<script>
  let { label, value, accent = 'blue' } = $props();
</script>

<article class={`stat-card accent-${accent}`}>
  <span class="stat-label">{label}</span>
  <strong>{value}</strong>
</article>
