import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';

// Configurar la URL base del API
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8001';

function App() {
  const [apiData, setApiData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [errorDetails, setErrorDetails] = useState(null);

  useEffect(() => {
    // Probar conexión con el backend usando proxy y URL directa
    const fetchData = async () => {
      try {
        // Intentar primero con el proxy (desde React)
        const response = await axios.get('/api/test/', {
          timeout: 5000
        });
        setApiData(response.data);
        setLoading(false);
      } catch (proxyError) {
        console.log('Error con proxy, intentando URL directa...', proxyError);
        try {
          // Si falla el proxy, intentar con URL directa
          const response = await axios.get(`${API_BASE_URL}/api/test/`, {
            timeout: 5000,
            headers: {
              'Content-Type': 'application/json',
            }
          });
          setApiData(response.data);
          setLoading(false);
        } catch (directError) {
          console.error('Error completo:', directError);
          setError(directError.message);
          setErrorDetails({
            message: directError.message,
            response: directError.response?.data,
            status: directError.response?.status,
            statusText: directError.response?.statusText,
            url: directError.config?.url
          });
          setLoading(false);
        }
      }
    };

    fetchData();
  }, []);

  return (
    <div className="App">
      <header className="App-header">
        <h1>Conecta DESAM</h1>
        <p>Bienvenido al sistema de gestión</p>
        
        {loading && <p>Cargando datos del servidor...</p>}
        
        {error && (
          <div style={{ color: '#ff6b6b', marginTop: '20px', textAlign: 'left', maxWidth: '600px' }}>
            <h3>❌ Error al conectar con el backend</h3>
            <div style={{ backgroundColor: 'rgba(255,107,107,0.1)', padding: '15px', borderRadius: '8px', marginTop: '10px' }}>
              <p><strong>Mensaje:</strong> {error}</p>
              {errorDetails && (
                <>
                  {errorDetails.status && (
                    <p><strong>Estado HTTP:</strong> {errorDetails.status} - {errorDetails.statusText}</p>
                  )}
                  {errorDetails.url && (
                    <p><strong>URL intentada:</strong> {errorDetails.url}</p>
                  )}
                  {errorDetails.response && (
                    <div style={{ marginTop: '10px' }}>
                      <strong>Respuesta del servidor:</strong>
                      <pre style={{ fontSize: '0.8em', overflow: 'auto', marginTop: '5px' }}>
                        {JSON.stringify(errorDetails.response, null, 2)}
                      </pre>
                    </div>
                  )}
                </>
              )}
            </div>
            <div style={{ marginTop: '15px', fontSize: '0.9em' }}>
              <p><strong>Verifica:</strong></p>
              <ul style={{ textAlign: 'left', marginTop: '5px' }}>
                <li>Que el servidor Django esté corriendo en el puerto 8001</li>
                <li>Accede directamente a: <a href={`${API_BASE_URL}/api/test/`} target="_blank" rel="noopener noreferrer" style={{ color: '#61dafb' }}>{API_BASE_URL}/api/test/</a></li>
                <li>Revisa la consola del navegador (F12) para más detalles</li>
              </ul>
            </div>
          </div>
        )}
        
        {apiData && (
          <div style={{ marginTop: '30px', textAlign: 'left', fontSize: '0.9em' }}>
            <h2>✅ Conexión exitosa con el backend</h2>
            <div style={{ backgroundColor: 'rgba(255,255,255,0.1)', padding: '20px', borderRadius: '8px', marginTop: '15px' }}>
              <p><strong>Estado:</strong> {apiData.status || 'OK'}</p>
              <p><strong>Mensaje:</strong> {apiData.message}</p>
              <p><strong>Versión:</strong> {apiData.version}</p>
              {apiData.backend && <p><strong>Backend:</strong> {apiData.backend}</p>}
              {apiData.frontend && <p><strong>Frontend:</strong> {apiData.frontend}</p>}
              {apiData.endpoints && (
                <div style={{ marginTop: '15px' }}>
                  <strong>Endpoints disponibles:</strong>
                  <ul style={{ marginTop: '10px', textAlign: 'left' }}>
                    {Object.entries(apiData.endpoints).map(([key, value]) => (
                      <li key={key}>
                        <strong>{key}:</strong> <a href={`${API_BASE_URL}${value}`} target="_blank" rel="noopener noreferrer" style={{ color: '#61dafb' }}>{value}</a>
                      </li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          </div>
        )}
      </header>
    </div>
  );
}

export default App;

