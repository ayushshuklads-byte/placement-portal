<template>
  <StudentLayout>

    <!-- Header -->
    <div class="d-flex justify-content-between align-items-center">
      <h2>My Profile</h2>
    </div>

    <div class="card p-4 mt-4" style="max-width: 500px;">

      <!-- Inputs -->
      <input v-model="form.name" class="form-control mb-3" placeholder="Name" />

      <input v-model="form.email" class="form-control mb-3" disabled />

      <input v-model="form.course" class="form-control mb-3" placeholder="Course" />

      <input v-model="form.cgpa" class="form-control mb-3" placeholder="CGPA" />

      <!-- Resume Upload -->
      <label class="form-label mt-2">Upload Resume</label>
      <input type="file" @change="handleFile" class="form-control mb-2" />

      <button 
        class="btn btn-success w-100 mb-3"
        @click="uploadResume"
        :disabled="!file"
      >
        Upload Resume
      </button>

      <!-- Update Profile -->
      <button 
        class="btn btn-primary w-100"
        @click="updateProfile"
      >
        Update Profile
      </button>

      <!-- Message -->
      <p class="mt-3 text-center text-success" v-if="message">
        {{ message }}
      </p>

    </div>

  </StudentLayout>
</template>

<script>
import StudentLayout from "./StudentLayout.vue"

export default {
  components: {
    StudentLayout
  },

  data() {
    return {
      form: {
        name: "",
        email: "",
        course: "",
        cgpa: ""
      },
      file: null,
      message: ""
    }
  },

  async mounted() {
    this.fetchProfile()
  },

  methods: {

    // Fetch Profile
    async fetchProfile() {
      const token = localStorage.getItem("token")

      const res = await fetch("http://127.0.0.1:5000/student/profile", {
        headers: {
          Authorization: "Bearer " + token
        }
      })

      const data = await res.json()

      this.form = {
        name: data.name,
        email: data.email,
        course: data.course,
        cgpa: data.cgpa
      }
    },

    // Handle file
    handleFile(e) {
      this.file = e.target.files[0]
    },

    // Upload Resume
    async uploadResume() {
      if (!this.file) {
        alert("Please select a file")
        return
      }

      const token = localStorage.getItem("token")

      const formData = new FormData()
      formData.append("file", this.file)

      const res = await fetch("http://127.0.0.1:5000/student/upload-resume", {
        method: "POST",
        headers: {
          Authorization: "Bearer " + token
        },
        body: formData
      })

      const data = await res.json()

      if (res.ok) {
        this.message = "Resume uploaded successfully"
      } else {
        this.message = data.error
      }
    },

    // Update Profile
    async updateProfile() {
      const token = localStorage.getItem("token")

      const res = await fetch("http://127.0.0.1:5000/student/profile", {
        method: "PUT",
        headers: {
          "Content-Type": "application/json",
          Authorization: "Bearer " + token
        },
        body: JSON.stringify(this.form)
      })

      const data = await res.json()

      if (res.ok) {
        this.message = "Profile updated successfully"
      } else {
        this.message = data.error
      }
    }

  }
}
</script>