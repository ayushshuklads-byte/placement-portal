<template>
  <div class="d-flex flex-column p-3 text-bg-dark" style="width: 280px;">

    <h4 class="text-white">Admin Panel</h4>
    <hr>

    <button class="btn btn-link text-white text-start" @click="$router.push('/admin')">
      Dashboard
    </button>

    <button class="btn btn-link text-white text-start" @click="$router.push('/admin/students')">
      Students
    </button>

    <button class="btn btn-link text-white text-start" @click="$router.push('/admin/companies')">
      Companies
    </button>

    <button class="btn btn-link text-white text-start" @click="$router.push('/admin/jobs')">
      Job Drives
    </button>

    <hr>

    <button class="btn btn-danger" @click="logout">
      Logout
    </button>

  </div>
</template>

<script>
export default {
  methods: {
    logout() {
      localStorage.clear()
      this.$router.push("/")
    }
  }
}
</script>