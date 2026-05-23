<template>
  <div class="container mt-5" style="max-width: 700px;">

    <!-- Header -->
    <div class="text-center mb-4">
      <h3 class="fw-bold">Placement Portal</h3>
      <p class="text-muted">Create your student account</p>
    </div>

    <!-- Card -->
    <div class="card shadow-lg p-4">

      <div class="row">

        <div class="col-md-6 mb-3">
          <input v-model="form.student_name" class="form-control" placeholder="Full Name" required/>
        </div>

        <div class="col-md-6 mb-3">
          <input v-model="form.email" type="email" class="form-control" placeholder="Email" required/>
        </div>

        <div class="col-md-6 mb-3">
          <input v-model="form.mobile_number" class="form-control" placeholder="Phone" maxlength="10"/>
        </div>

        <div class="col-md-6 mb-3">
          <input v-model="form.college_name" class="form-control" placeholder="College" required/>
        </div>

        <div class="col-md-6 mb-3">
          <input v-model="form.course" class="form-control" placeholder="Course" />
        </div>

        <div class="col-md-6 mb-3">
          <input v-model="form.grad_year" class="form-control" placeholder="Graduation Year" required/>
        </div>
        <div class="col-md-12 mb-3">
          <input v-model="form.skills" class="form-control"
            placeholder="Skills (comma separated, e.g. Python, ML, SQL)" required/>
        </div>

        <div class="col-md-6 mb-3">
          <input v-model="form.cgpa" class="form-control" placeholder="CGPA" required />
        </div>

        <div class="col-md-6 mb-3">
          <input v-model="form.password" type="password" class="form-control" placeholder="Password" />
        </div>

        <div class="col-md-6 mb-3">
          <input v-model="confirmPassword" type="password" class="form-control" placeholder="Confirm Password" />
        </div>

        <!-- Resume Upload -->
        <div class="col-md-12 mb-3">
          <label class="form-label">Upload Resume (Optional)</label>
          <input type="file" @change="handleFile" class="form-control" />
        </div>

      </div>

      <button class="btn btn-dark w-100 mt-3" @click="register" :disabled="loading">
        {{ loading ? "Registering..." : "Register" }}
      </button>

      <p class="text-danger mt-2 text-center">{{ message }}</p>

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
        student_name: "",
        email: "",
        mobile_number: "",
        college_name: "",
        course: "",
        grad_year: "",
        cgpa: "",
        skills: "",
        password: ""
      },
      confirmPassword: "",
      file: null,
      message: "",
      loading: false
    }
  },

  methods: {

    handleFile(e) {
      this.file = e.target.files[0]
    },

    async register() {

      if (
  !this.form.student_name.trim() ||
  !this.form.email.trim() ||
  !this.form.mobile_number.trim() ||
  !this.form.college_name.trim() ||
  !this.form.grad_year ||
  !this.form.cgpa ||
  !this.form.skills.trim() ||
  !this.form.password
) {
  this.message = "Please fill all required fields"
  return
}

      if (this.form.password !== this.confirmPassword) {
        this.message = "Passwords do not match "
        return
      }
       if (this.form.mobile_number.length !== 10) {
        this.message = "Phone must be 10 digits "
        return
      }
      if (this.form.cgpa < 0 || this.form.cgpa > 10) {
  this.message = "CGPA must be between 0 and 10"
  return
}


const year = parseInt(this.form.grad_year)
if (year < 2025 || year > 2047) {
  this.message = "Invalid graduation year"
  return
}



      this.loading = true
      this.message = ""

      const formData = new FormData()

      // append all fields
      for (let key in this.form) {
        formData.append(key, this.form[key])
      }

      // append file if exists
      if (this.file) {
        formData.append("file", this.file)
      }

      try {
        const res = await fetch("http://127.0.0.1:5000/register/student", {
          method: "POST",
          body: formData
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

      this.loading = false
    }

  }
}
</script>