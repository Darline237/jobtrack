import { useNavigate } from "react-router-dom"

function Dashboard() {
  const navigate = useNavigate()

  function handleLogout() {
  localStorage.removeItem("access_token")
  navigate("/login")
}

  return (
    <div>
      <h1>Bienvenue sur JobTrack !</h1>
      <p>Voici votre tableau de bord.</p>

      <button onClick={handleLogout}>
        Se déconnecter
      </button>
    </div>
  )
}

export default Dashboard