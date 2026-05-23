<template>
  <div class="vh-100 d-flex align-items-center">

    <div class="container">
      <div class="row justify-content-center">
        <div class="col-md-5">

          <!-- Logo + Title -->
          <div class="text-center mb-4">
            <!-- <div class="logo-box mb-3">
              <img src="/logo.png" width="120" class="img-fluid">
            </div> -->
            <h2 class="fw-bold">PlacementPortal</h2>
            <p class="text-muted">Login to your account</p>
          </div>

          <!-- Card -->
          <div class="card shadow-lg border-0 p-4 login-card">

            <div class="mb-3">
              <label class="form-label">Email</label>
              <input v-model="email" type="email" class="form-control form-control-lg" placeholder="Enter email">
            </div>

            <div class="mb-3">
              <label class="form-label">Password</label>
              <input v-model="password" type="password" class="form-control form-control-lg" placeholder="Enter password">
            </div>

            <button class="btn btn-warning w-100 mt-2" @click="login">
              Login
            </button>

            <p class="text-danger mt-2 text-center">{{ message }}</p>

            <div class="text-center mt-3">
              Don't have an account?<br>
              <span @click="$router.push('/register/student')" style="cursor:pointer">
                Student Register
              </span><br>
              <span @click="$router.push('/register/company')" style="cursor:pointer">
                Company Register
              </span>
            </div>

          </div>

          <div class="text-center mt-4">
            <span @click="$router.push('/')" style="cursor:pointer" class="text-muted">
              ← Back to Home
            </span>
          </div>

        </div>
      </div>
    </div>

  </div>
</template>

<script>
export default {
  data() {
    return {
      email: "",
      password: "",
      message: ""
    }
  },

  methods: {
    async login() {
      try {
        const res = await fetch("http://127.0.0.1:5000/login", {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            email: this.email,
            password: this.password
          })
        })

        const data = await res.json()
        console.log("login Response:", data);
        

        if (res.ok) {
          localStorage.setItem("token", data.token)

          if (data.role === "admin") this.$router.push("/admin")
          else if (data.role === "company") this.$router.push("/company")
          else this.$router.push("/student")

        } else {
          this.message = data.error
        }

      } catch (err) {
        this.message = "Server error"
      }
    }
  }
}
</script>

<style>
body {
  background-color: #f3f6fb;
}

.login-card {
  border-radius: 15px;
}

.logo-box {
  width: 60px;
  height: 60px;
  background-color: #ffffff;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: auto;
}
</style>