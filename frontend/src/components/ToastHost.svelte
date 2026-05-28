<svelte:options runes={true} />

<script>
  import { dismissToast } from '../state/app.svelte.js';

  let { toasts = [] } = $props();
</script>

<div class="toast-host" aria-live="polite" aria-atomic="true">
  {#each toasts as toast (toast.id)}
    <button class={`toast toast-${toast.type}`} onclick={() => dismissToast(toast.id)}>
      <strong>{toast.type === 'error' ? 'Error' : toast.type === 'success' ? 'Éxito' : 'Aviso'}</strong>
      <span>{toast.message}</span>
    </button>
  {/each}
</div>
