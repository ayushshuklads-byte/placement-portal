<template>
  <div class="sidebar d-flex flex-column p-3 text-bg-dark">

    <!-- Title -->
    <h4 class="text-white mb-3">Company Panel</h4>
    <hr class="text-secondary" />

    <!-- Navigation -->
    <ul class="nav nav-pills flex-column mb-auto">

      <li>
        <button 
          class="nav-link text-start"
          :class="isActive('/company')"
          @click="go('/company')"
        >
          📊 Dashboard
        </button>
      </li>

      <li>
        <button 
          class="nav-link text-start"
          :class="isActive('/company/jobs')"
          @click="go('/company/jobs')"
        >
          💼 Job Drives
        </button>
      </li>

      <li>
        <button 
          class="nav-link text-start"
          :class="isActive('/company/profile')"
          @click="go('/company/profile')"
        >
          👤 Profile
        </button>
      </li>

    </ul>

    <hr class="text-secondary" />

    <!-- Logout -->
    <button class="btn btn-danger w-100" @click="logout">
      Logout
    </button>

  </div>
</template>

<script>
export default {
  methods: {
    go(path) {
      this.$router.push(path)
    },

    logout() {
      localStorage.clear()
      this.$router.push("/")
    },

    isActive(path) {
      return this.$route.path.startsWith(path)
        ? "active bg-primary text-white"
        : "text-white"
    }
  }
}
</script>

<style>
.sidebar {
  width: 260px;
  height: 100vh;
}

.nav-link {
  border-radius: 8px;
  margin-bottom: 5px;
  padding: 10px;
  transition: 0.2s;
}

.nav-link:hover {
  background-color: #0d6efd;
  color: white;
}
</style>