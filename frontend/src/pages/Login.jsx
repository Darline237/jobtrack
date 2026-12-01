import { useState } from "react"
import { Link, useNavigate } from "react-router-dom"

function Login() {
  const [email, setEmail] = useState("")
  const [password, setPassword] = useState("")
  const [message, setMessage] = useState("")
  const [loading, setLoading] = useState(false)
  const navigate = useNavigate()

  async function handleSubmit(event) {
    event.preventDefault()

    setMessage("")
    setLoading(true)
    
    try {
      const response = await fetch("http://127.0.0.1:8000/login", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          email: email,
          mot_de_passe: password,
        }),
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || "Une erreur est survenue.")
      }

      // Enregistrer le token JWT
      localStorage.setItem("access_token", data.access_token)
      
      navigate("/dashboard") 

    } catch (error) {
      setMessage(
        error.message === "Failed to fetch"
          ? "Impossible de contacter le serveur. Vérifie que FastAPI est démarré."
          : error.message
      )
    } finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <h1>Connexion à JobTrack</h1>

      {message && <p>{message}</p>}

      <form onSubmit={handleSubmit}>
        
        <div>
          <label htmlFor="email">Adresse e-mail</label>
          <input
            id="email"
            type="email"
            value={email}
            onChange={(event) => setEmail(event.target.value)}
            required
          />
        </div>

        <div>
          <label htmlFor="password">Mot de passe</label>
          <input
            id="password"
            type="password"
            value={password}
            onChange={(event) => setPassword(event.target.value)}
            required
          />
        </div>

        <button type="submit" disabled={loading}>
          {loading ? "Connexion en cours..." : "Se connecter" }
        </button>
      </form>
      <p>
          Vous n'avez pas encore de compte ?
          <Link to="/register"> Créer un compte</Link>
      </p>
    </div>
  )
}

export default Login