<template>
  <div class="d-flex flex-column p-3 text-bg-dark" style="width: 280px;">

    <h4 class="text-white">Student Panel</h4>
    <hr>

    <button class="btn btn-link text-white text-start" @click="$router.push('/student')">
      Dashboard
    </button>

    <button class="btn btn-link text-white text-start" @click="$router.push('/student/jobs')">
      Job Drives
    </button>

    <button class="btn btn-link text-white text-start" @click="$router.push('/student/profile')">
      Profile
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