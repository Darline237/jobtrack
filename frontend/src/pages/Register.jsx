import { useState } from "react"
import { Link } from "react-router-dom"

function Register() {
  
async function handleSubmit(event) {
  event.preventDefault()

  if (password !== confirmPassword) {
    setError("Les mots de passe ne correspondent pas")
    setSuccess("")
    return
  }

  setError("")
  setSuccess("")
  setLoading(true)

  try {
    const response = await fetch("http://127.0.0.1:8000/utilisateurs", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        nom: name,
        email: email,
        mot_de_passe: password,
      }),
    })

    const data = await response.json()

    if (!response.ok) {
      throw new Error(
        data.detail || "Une erreur est survenue lors de la création du compte."
      )
    }

    setSuccess(data.message)
    setName("")
    setEmail("")
    setPassword("")
    setConfirmPassword("")
  } catch (error) {
    setError(
      error.message === "Failed to fetch"
        ? "Impossible de contacter le serveur. Vérifie que FastAPI est démarré."
        : error.message
    )
  } finally {
    setLoading(false)
  }
}

  const [name, setName] = useState("")
  const [email, setEmail] = useState("")
  const[password, setPassword] = useState("")
  const [confirmPassword, setConfirmPassword] = useState("")
  const [error, setError] = useState("")
  const [success, setSuccess] = useState("")
  const [loading, setLoading] = useState(false)
  return (
    
    <div>
      <h1>Creer compte</h1>

      {error && <p>{error}</p>}
      {success && <p>{success}</p>}

      <form onSubmit={handleSubmit}>
        

      <label>Nom</label>
      <input type="text"
      value={name}
      onChange={(event) => setName(event.target.value)}
      /> <br />

      <label>Email</label> 
      <input type="email"
      value={email}
      onChange={(event) => setEmail(event.target.value)}/><br />

      <label>Mot de passe</label>
      <input type="password"
      value={password}
      onChange={(event) => setPassword(event.target.value)}/> <br />

      <label>Confirmer le mot de passe</label>
      <input type="password"
      value={confirmPassword}
      onChange={(event) => setConfirmPassword(event.target.value)}/> <br /><br />

      <button type="submit" disabled={loading}>
        {loading ? "Création en cours..." : "Créer mon compte"}
      </button>

      </form>
      <p>
        Vous avez déjà un compte ?
       <Link to="/login"> Se connecter </Link>
      </p>
    </div>

  )
}


export default Register