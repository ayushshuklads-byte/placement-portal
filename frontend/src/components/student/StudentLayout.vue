<template>
  <div class="d-flex vh-100">

    <!-- Sidebar -->
    <StudentSidebar />

    <!-- Main Content -->
    <div class="flex-grow-1 p-4 overflow-auto">
      <slot />
    </div>

  </div>
</template>

<script>
import StudentSidebar from "./StudentSidebar.vue"

export default {
  components: {
    StudentSidebar
  }
}
</script>