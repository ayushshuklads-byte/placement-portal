import { createRouter, createWebHistory } from "vue-router"
import Home from "./components/auth/Home.vue"
import Login from "./components/auth/Login.vue"
import RegisterStudent from "./components/auth/RegisterStudent.vue"
import RegisterCompany from "./components/auth/RegisterCompany.vue"
import AdminDashboard from "./components/admin/AdminDashboard.vue"
import CompanyDashboard from "./components/company/CompanyDashboard.vue"
import StudentDashboard from "./components/student/StudentDashboard.vue"
import StudentJobs from "./components/student/StudentJobs.vue"
import JobApplications from "./components/company/JobApplications.vue"
import CompanyJobs from "./components/company/CompanyJobs.vue"
import AdminStudents from "./components/admin/AdminStudents.vue"
import AdminCompanies from "./components/admin/AdminCompanies.vue"
import AdminJobs from "./components/admin/AdminJobs.vue"
import AdminJobDetail from "./components/admin/AdminJobDetail.vue"
import StudentProfile from "./components/student/StudentProfile.vue"
import CompanyProfile from "./components/company/CompanyProfile.vue"
import StudentApplications from "./components/student/StudentApplications.vue"











const routes = [
  { path: "/", component: Home },
  {path: "/login", component: Login},
  {path: "/register/company", component:RegisterCompany},
  {path: "/register/student", component:RegisterStudent},
  { path: "/admin", component: AdminDashboard },
  { path: "/company", component: CompanyDashboard },
  { path: "/student", component: StudentDashboard},
  {path: "/student/jobs", component: StudentJobs },
  { path: "/company/job/:id", component: JobApplications },
  { path: "/company/jobs", component: CompanyJobs },
  { path: "/admin/students", component: AdminStudents },
  { path: "/admin/companies", component: AdminCompanies },
  { path: "/admin/jobs", component: AdminJobs },
  { path: "/admin/job/:id", component: AdminJobDetail },

  { path: "/student/profile", component: StudentProfile },

{ path: "/company/profile", component: CompanyProfile },
{
  path: "/student/applications",component: StudentApplications
}

]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router