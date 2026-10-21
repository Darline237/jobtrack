import { useState } from "react"
function Register() {
  function handleSubmit(event) {
  event.preventDefault()
  if (password !== confirmPassword) {
  setError("Les mots de passe ne correspondent pas")
  return
}
  setError("")

  console.log("Nom :", name)
  console.log("Email :", email)
  console.log("Mot de passe :", password)
}
  const [name, setName] = useState("")
  const [email, setEmail] = useState("")
  const[password, setPassword] = useState("")
  const [confirmPassword, setConfirmPassword] = useState("")
  const [error, setError] = useState("")
  return (
    
    <div>
      <h1>Creer compte</h1>

      {error && <p>{error}</p>}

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
      <input type="passzword"
      value={confirmPassword}
      onChange={(event) => setConfirmPassword(event.target.value)}/> <br /><br />

      <button type="submit">
        Creer mon compte
      </button>

      </form>
    </div>

  )
}


export default Register