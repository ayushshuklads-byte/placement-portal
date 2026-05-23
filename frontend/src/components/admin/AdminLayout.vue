<template>
  <div class="d-flex vh-100">

    <!-- Sidebar -->
    <AdminSidebar />

    <!-- Main Content -->
    <div class="flex-grow-1 p-4 overflow-auto">
      <slot />
    </div>

  </div>
</template>

<script>
import AdminSidebar from "./AdminSidebar.vue"

export default {
  components: {
    AdminSidebar
  }
}
</script>