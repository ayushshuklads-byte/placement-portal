<template>
  <div class="d-flex vh-100">

    <!-- Sidebar -->
    <CompanySidebar />

    <!-- Main Content -->
    <div class="flex-grow-1 p-4 overflow-auto">
      <slot />
    </div>

  </div>
</template>

<script>
import CompanySidebar from "./CompanySidebar.vue"

export default {
  components: {
    CompanySidebar
  }
}
</script>