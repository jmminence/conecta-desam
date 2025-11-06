import { useNavigate } from 'react-router-dom'
import { useAuthStore } from '../stores/auth'

type App = {
  id: string
  name: string
  description: string
  icon: string
  color: string
  gradient: string
  url?: string
}

const apps: App[] = [
  {
    id: 'rrhh',
    name: 'Conecta RRHH',
    description: 'Gestión de recursos humanos',
    icon: '👥',
    color: 'from-blue-500 to-blue-600',
    gradient: 'bg-gradient-to-br from-blue-500 to-blue-600',
    url: 'http://127.0.0.1:8000/',
  },
  {
    id: 'operaciones',
    name: 'Conecta Operaciones',
    description: 'Gestión de operaciones',
    icon: '⚙️',
    color: 'from-green-500 to-green-600',
    gradient: 'bg-gradient-to-br from-green-500 to-green-600',
  },
  {
    id: 'licitaciones',
    name: 'Conecta Licitaciones',
    description: 'Gestión de licitaciones',
    icon: '📋',
    color: 'from-purple-500 to-purple-600',
    gradient: 'bg-gradient-to-br from-purple-500 to-purple-600',
  },
  {
    id: 'informatica',
    name: 'Conecta Informática',
    description: 'Gestión de TI',
    icon: '💻',
    color: 'from-orange-500 to-orange-600',
    gradient: 'bg-gradient-to-br from-orange-500 to-orange-600',
  },
  {
    id: 'comisiones de servicios',
    name: 'Comisiones de Servicios',
    description: 'Gestión de comisiones de servicios',
    icon: '💰',
    color: 'from-yellow-500 to-yellow-600',
    gradient: 'bg-gradient-to-br from-yellow-500 to-yellow-600',
    url: 'http://10.129.96.21:5173/login',
  },
  {
    id: 'siaach',
    name: 'Siaach',
    description: 'Sistema de exámenes para doctores',
    icon: '🩺',
    color: 'from-red-500 to-red-600',
    gradient: 'bg-gradient-to-br from-red-500 to-red-600',
    url: 'http://10.129.96.25/siaach/',
  },
  {
    id: 'ticket',
    name: 'Ticket',
    description: 'Sistema de tickets y soporte',
    icon: '🎫',
    color: 'from-teal-500 to-teal-600',
    gradient: 'bg-gradient-to-br from-teal-500 to-teal-600',
  },
]

export default function Hub() {
  const user = useAuthStore(s => s.user)
  const logout = useAuthStore(s => s.logout)
  const navigate = useNavigate()

  const handleLogout = async () => {
    await logout()
    navigate('/login')
  }

  const handleAppClick = (app: App) => {
    if (app.url) {
      // Obtener el token de acceso del store
      const accessToken = useAuthStore.getState().accessToken
      
      // Construir la URL con el token como parámetro
      const url = new URL(app.url)
      
      // Agregar el token JWT como parámetro de consulta
      if (accessToken) {
        url.searchParams.set('token', accessToken)
        // También puedes pasar información del usuario si es necesario
        if (user) {
          url.searchParams.set('rut', user.usuario_rut)
          url.searchParams.set('nombre', user.nombre_completo)
        }
      }
      
      // Redirigir a la URL con el token
      window.location.href = url.toString()
    } else {
      // Si no tiene URL, puedes agregar lógica de navegación interna aquí
      console.log(`Abriendo aplicación: ${app.id}`)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900">
      {/* Header */}
      <header className="glass border-b border-slate-700/50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-2xl font-bold text-white">Conecta DESAM</h1>
              <p className="text-sm text-slate-400 mt-1">
                Bienvenido, {user?.nombre_completo || 'Usuario'}
              </p>
            </div>
            <div className="flex items-center gap-4">
              <div className="text-right">
                <p className="text-sm text-white font-medium">{user?.rol_nombre || 'Usuario'}</p>
                <p className="text-xs text-slate-400">{user?.email}</p>
              </div>
              <button
                onClick={handleLogout}
                className="px-4 py-2 rounded-lg bg-slate-700 hover:bg-slate-600 text-white text-sm font-medium transition">
                Cerrar Sesión
              </button>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="mb-8">
          <h2 className="text-3xl font-bold text-white mb-2">Centro de Aplicaciones</h2>
          <p className="text-slate-400">Selecciona una aplicación para comenzar</p>
        </div>

        {/* Apps Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {apps.map((app) => (
            <button
              key={app.id}
              onClick={() => handleAppClick(app)}
              className="group relative overflow-hidden glass rounded-2xl p-6 hover:scale-105 transition-all duration-300 text-center border border-slate-700/50 hover:border-slate-600">
              {/* Background Gradient on Hover */}
              <div className={`absolute inset-0 ${app.gradient} opacity-0 group-hover:opacity-10 transition-opacity duration-300`} />
              
              {/* Content */}
              <div className="relative z-10 flex flex-col items-center">
                <div className={`w-16 h-16 rounded-xl ${app.gradient} flex items-center justify-center text-3xl mb-4 shadow-lg`}>
                  {app.icon}
                </div>
                <h3 className="text-xl font-bold text-white mb-2 group-hover:text-teal-400 transition-colors">
                  {app.name}
                </h3>
                <p className="text-slate-400 text-sm mb-4">{app.description}</p>
                
                {/* Arrow indicator */}
                <div className="flex items-center justify-center text-teal-400 opacity-0 group-hover:opacity-100 transition-opacity">
                  <span className="text-sm font-medium">Abrir aplicación</span>
                  <svg className="w-4 h-4 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                  </svg>
                </div>
              </div>
            </button>
          ))}
        </div>
      </main>
    </div>
  )
}

