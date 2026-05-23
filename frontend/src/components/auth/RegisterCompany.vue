<template>
  <div class="container mt-5" style="max-width: 700px;">

    <div class="text-center mb-4">
      <h3 class="fw-bold">Placement Portal</h3>
      <p class="text-muted">Create company account</p>
    </div>

    <div class="card shadow-lg p-4">

      <div class="row">

        <div class="col-md-6 mb-3">
          <input v-model="form.company_name" class="form-control" placeholder="Company Name" required/>
        </div>

        <div class="col-md-6 mb-3">
          <input v-model="form.email" class="form-control" placeholder="Email" required/>
        </div>

        <div class="col-md-6 mb-3">
          <input v-model="form.mobile_number" class="form-control" placeholder="Phone" maxlength="10"/>
        </div>

        <div class="col-md-6 mb-3">
          <input v-model="form.location" class="form-control" placeholder="Location" required/>
        </div>

        <div class="col-md-12 mb-3">
          <textarea v-model="form.description" class="form-control" placeholder="Description"></textarea>
        </div>

        <div class="col-md-6 mb-3">
          <input v-model="form.password" type="password" class="form-control" placeholder="Password" />
        </div>

         <div class="col-md-6 mb-3">
          <input v-model="confirmpassword" type="password" class="form-control" placeholder="Confirm Password" />
        </div>

      </div>

      <button class="btn btn-dark w-100 mt-3" @click="register">
        Register
      </button>

      <p class="text-danger mt-2">{{ message }}</p>

      <div class="text-center mt-3">
        Already have account? 
        <span class="text-primary" @click="$router.push('/login')" style="cursor:pointer">
          Login
        </span>
      </div>

    </div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      form: {
        company_name: "",
        email: "",
        mobile_number: "",
        location: "",
        description: "",
        password: ""
      },
      confirmpassword: "",
      message: ""
    }
  },

  methods: {


    async register() {

    if (!this.form.email.trim()) {
  this.message = "Email is required "
  return
}
if (!this.form.description.trim()) {
  this.message = "Description is required "
  return
}
      if (!this.form.password) {
  this.message = "Password is required"
  return
}

if (!this.confirmpassword) {
  this.message = "Confirm password is required"
  console.log(this.confirmpassword)
  return
}

if (this.form.password !== this.confirmpassword) {
  this.message = "Passwords do not match"
  return
}

      if (this.form.mobile_number.length !== 10) {
        this.message = "Phone must be 10 digits "
        return
      }

      try {
        const res = await fetch("http://127.0.0.1:5000/register/company", {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify(this.form)
        })

        const data = await res.json()

        if (res.ok) {
          this.$router.push("/login")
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