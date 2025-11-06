import { useState, useEffect } from 'react'
import { useNavigate, useSearchParams } from 'react-router-dom'
import { useAuthStore } from '../stores/auth'

export default function Login() {
  const navigate = useNavigate()
  const [searchParams] = useSearchParams()
  const login = useAuthStore(s => s.login)
  const [rut, setRut] = useState('')
  const [password, setPassword] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  // Verificar si el token expiró
  useEffect(() => {
    if (searchParams.get('token_expired') === 'true') {
      setError('Su token ha expirado, debe volver a iniciar sesión')
      // Limpiar el parámetro de la URL
      navigate('/login', { replace: true })
    }
  }, [searchParams, navigate])

  const onSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError(null)
    setLoading(true)
    try {
      await login(rut.trim(), password)
      navigate('/')
    } catch (err: any) {
      console.error('Error de login:', err)
      const errorMsg = err?.response?.data?.error || 
                       err?.response?.data?.detail || 
                       err?.message || 
                       'Error al iniciar sesión. Verifica tus credenciales.'
      setError(errorMsg)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen grid place-items-center bg-[radial-gradient(ellipse_at_top,_var(--tw-gradient-stops))] from-slate-800 via-slate-900 to-black text-white">
      <div className="w-full max-w-md p-8 glass rounded-2xl shadow-xl">
        <div className="mb-8 text-center">
          <h1 className="text-3xl font-bold">Conecta DESAM</h1>
          <p className="opacity-80 mt-1">Inicio de sesión</p>
        </div>
        <form onSubmit={onSubmit} className="space-y-4">
          <div>
            <label className="block mb-1 text-sm opacity-80">RUT</label>
            <input
              className="w-full px-4 py-3 rounded-xl bg-slate-800/60 border border-slate-700 focus:outline-none focus:ring-2 focus:ring-teal-500"
              placeholder="12345678-9"
              value={rut}
              onChange={(e) => setRut(e.target.value)}
              required
            />
          </div>
          <div>
            <label className="block mb-1 text-sm opacity-80">Contraseña</label>
            <input
              type="password"
              className="w-full px-4 py-3 rounded-xl bg-slate-800/60 border border-slate-700 focus:outline-none focus:ring-2 focus:ring-teal-500"
              placeholder="••••••••"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />
          </div>

          {error && (
            <div className={`text-sm rounded-lg px-4 py-3 border ${
              error.includes('expirado') 
                ? 'text-yellow-300 bg-yellow-900/30 border-yellow-700' 
                : 'text-red-400 bg-red-900/20 border-red-800'
            }`}>
              <div className="flex items-center gap-2">
                <span className="text-lg">
                  {error.includes('expirado') ? '⚠️' : '❌'}
                </span>
                <span>{error}</span>
              </div>
            </div>
          )}

          <button
            type="submit"
            disabled={loading}
            className="w-full py-3 rounded-xl bg-teal-500 hover:bg-teal-400 disabled:opacity-60 font-semibold transition">
            {loading ? 'Ingresando…' : 'Ingresar'}
          </button>
        </form>

        <div className="mt-6 text-xs opacity-60 text-center">
          <p>Backend: http://127.0.0.1:8001</p>
        </div>
      </div>
    </div>
  )
}


