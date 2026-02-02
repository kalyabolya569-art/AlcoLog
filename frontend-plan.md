# План разработки Frontend для AlcoLog Mobile Application

**Версия документа:** 1.0  
**Дата создания:** 2025-01-31  
**Разработчик:** Senior Fullstack Developer  
**Стек технологий:** React Native 0.76+ | TypeScript | Expo | Zustand | React Query | Firebase

---

## 📋 Содержание

1. [Обзор проекта](#1-обзор-проекта)
2. [Архитектура и технический стек](#2-архитектура-и-технический-стек)
3. [Этап 0: Подготовка и настройка окружения](#этап-0-подготовка-и-настройка-окружения)
4. [Этап 1: Фундамент проекта (Недели 1-2)](#этап-1-фундамент-проекта-недели-1-2)
5. [Этап 2: Аутентификация и навигация (Недели 3-4)](#этап-2-аутентификация-и-навигация-недели-3-4)
6. [Этап 3: Ежедневная отметка и CRUD (Недели 5-6)](#этап-3-ежедневная-отметка-and-crud-недели-5-6)
7. [Этап 4: История и статистика (Недели 7-8)](#этап-4-история-и-статистика-недели-7-8)
8. [Этап 5: Статьи и еженедельные отчёты (Недели 9-10)](#этап-5-статьи-и-еженедельные-отчёты-недели-9-10)
9. [Этап 6: Push-уведомления (Неделя 11)](#этап-6-push-уведомления-неделя-11)
10. [Этап 7: Offline режим и синхронизация (Неделя 12)](#этап-7-offline-режим-и-синхронизация-неделя-12)
11. [Этап 8: Полировка и подготовка к MVP (Недели 13-14)](#этап-8-полировка-и-подготовка-k-mvp-недели-13-14)
12. [Этап 9: Тестирование и релиз (Недели 15-16)](#этап-9-тестирование-и-релиз-недели-15-16)
13. [Чек-лист готовности MVP](#чек-лист-готовности-mvp)
14. [Расчёт трудозатрат и ресурсов](#расчёт-трудозатрат-и-ресурсов)

---

## 1. Обзор проекта

### 1.1 Бизнес-концепция

**AlcoLog** — мобильное приложение для отслеживания употребления алкоголя с ежедневной отметкой и еженедельной персонализированной аналитикой.

### 1.2 Ключевые функции MVP

| Функция | Описание |
|--------|----------|
| **Ежедневная отметка** | Кнопка "Я пил" / "Я не пил" с привязкой к дате |
| **История** | Календарь/список записей за последние 7-30 дней |
| **Еженедельный отчёт** | Автоматический по понедельникам с персонализированным сообщением |
| **Статьи** | Мотивационный контент от проверенных источников |
| **Напоминания** | Push-уведомления о пропущенных отметках |

### 1.3 Монетизация

- **Free**: Базовые функции (7 дней истории, простые отчёты)
- **Premium ($2.99/месяц)**: Расширенная история, детальная аналитика, экспорт данных

---

## 2. Архитектура и технический стек

### 2.1 Выбор технологии

```
┌─────────────────────────────────────────────────────────────┐
│                    FRONTEND (Mobile)                        │
│  ┌────────────────────────────────────────────────────────┐  │
│  │              React Native 0.76+                       │  │
│  │  ┌───────────────────────────────────────────────────┐ │  │
│  │  │         Expo (Development & Build)              │ │  │
│  │  └───────────────────────────────────────────────────┘ │  │
│  │  ┌───────────────────────────────────────────────────┐ │  │
│  │  │          TypeScript 5.3+ (Type Safety)          │ │  │
│  │  └───────────────────────────────────────────────────┘ │  │
│  │  ┌───────────────────────────────────────────────────┐ │  │
│  │  │         Navigation: React Navigation 6.1+        │ │  │
│  │  └───────────────────────────────────────────────────┘ │  │
│  │  ┌───────────────────────────────────────────────────┐ │  │
│  │  │    State: Zustand 4.5+ (Simple & Fast)           │  │  │
│  │  └───────────────────────────────────────────────────┘ │  │
│  │  ┌───────────────────────────────────────────────────┐ │  │
│  │  │      API: TanStack Query 5.0+ (Cache & Retry)    │  │  │
│  │  └───────────────────────────────────────────────────┘ │  │
│  │  └───────────────────────────────────────────────────┘  │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            │ HTTPS/REST API
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                    BACKEND (FastAPI)                       │
│                   (Разработан отдельно)                    │
└─────────────────────────────────────────────────────────────┘
```

### 2.2 Зависимости проекта

```json
{
  "name": "alcolog-mobile",
  "version": "1.0.0",
  "private": true,
  "scripts": {
    "start": "expo start",
    "android": "expo run:android",
    "ios": "expo run:ios",
    "test": "jest",
    "lint": "eslint . --ext .ts,.tsx",
    "typecheck": "tsc --noEmit"
  },
  "dependencies": {
    "react": "18.2.0",
    "react-native": "0.76.1",
    "expo": "~52.0.0",
    "expo-status-bar": "~2.0.0",
    "expo-device": "~7.0.1",
    
    "expo-router": "~4.0.0",
    "@react-navigation/native": "^6.1.0",
    "@react-navigation/native-stack": "^6.1.0",
    "react-native-screens": "~4.5.0",
    "react-native-safe-area-context": "~4.10.0",
    "react-native-gesture-handler": "~2.20.0",
    "react-native-reanimated": "~3.16.0",
    
    "zustand": "^4.5.0",
    "zustand-persist": "^1.0.0",
    "@tanstack/react-query": "^5.0.0",
    
    "@react-native-async-storage/async-storage": "^1.23.0",
    "react-native-mmkv-storage": "^2.12.0",
    "expo-secure-store": "~14.0.0",
    
    "@react-native-firebase/app": "^20.0.0",
    "@react-native-firebase/messaging": "^20.0.0",
    "@react-native-firebase/crashlytics": "^20.0.0",
    "@react-native-firebase/analytics": "^20.0.0",
    
    "axios": "^1.7.0",
    "date-fns": "^3.0.0",
    "react-hook-form": "^7.51.0",
    "yup": "^1.4.0",
    "react-native-svg": "^15.8.0",
    "react-native-calendars": "^1.1304.0",
    "react-native-chart-kit": "^6.12.0",
    "victory-native": "^36.9.0",
    
    "react-native-modal": "^13.0.1",
    "react-native-toast-message": "^2.2.0",
    "@react-native-community/netinfo": "^11.4.0",
    "react-native-permissions": "^4.1.5"
  },
  "devDependencies": {
    "@types/react": "~18.2.0",
    "@types/react-native": "~0.73.0",
    "typescript": "^5.3.3",
    "@typescript-eslint/eslint-plugin": "^7.0.0",
    "eslint": "^9.0.0",
    "eslint-plugin-react-native": "^4.6.0",
    "prettier": "^3.2.0",
    "jest": "^29.0.0",
    "react-test-renderer": "^18.0.0"
  }
}
```

---

## Этап 0: Подготовка и настройка окружения

**Цель:** Настроить development окружение и структуру проекта  
**Срок:** 1-2 дня  
**Необходимые ресурсы:** Developer workstation

### Задачи:

#### 0.1. Установка ПО

```bash
# 1. Установить Node.js 20+ (LTS версия)
brew install node

# 2. Установить Expo CLI
npm install -g expo-cli

# 3. Установить EAS CLI (для builds)
npm install -g eas-cli

# 4. Проверить установку
node --version  # должно быть v20+
npm --version
expo --version
```

#### 0.2. Создание проекта

```bash
# Создаём новый Expo проект
npx create-expo-app@latest AlcoLog

# Переходим в директорию
cd AlcoLog

# Или используем шаблон с React Navigation
npx create-expo-app --template blank-typescript
```

#### 0.3. Установка зависимостей

```bash
# Основные зависимости
npm install zustand zustand-persist
npm install @tanstack/react-query
npm install axios
npm install date-fns

# Навигация
npx expo install react-native-screens react-native-safe-area-context
npm install @react-navigation/native @react-navigation/native-stack

# Хранилище
npx expo install @react-native-async-storage/async-storage
npx expo install expo-secure-store

# Firebase
npx expo install @react-native-firebase/app @react-native-firebase/messaging

# UI библиотеки
npx expo install react-native-svg
npm install react-native-calendars react-native-chart-kit react-native-modal

# Утилиты
npm install react-native-permissions @react-native-community/netinfo
npm install react-native-toast-message
```

#### 0.4. Инициализация TypeScript

```bash
# Создаём tsconfig.json
npx tsc --init

# Или используем готовый конфиг от Expo
```

#### 0.5. Конфигурация EAS (для Android builds)

```bash
# Инициализация EAS
eas build:configure

# Настройка проекта
eas build:run
```

### ✅ Критерии приёмки этапа 0:

- [ ] Node.js 20+ установлен
- [ ] Expo CLI установлен
- [ ] Проект создан через `npx create-expo-app`
- [ TypeScript настроен
- [ ] Основные зависимости установлены
- [] Проект запускается (`expo start`)
- [ ] Expo Go app открывается в эмуляторе

---

## Этап 1: Фундамент проекта (Недели 1-2)

**Цель:** Создать базовую структуру приложения, навигацию и систему конфигурации  
**Срок:** 10-14 дней  
**Необходимые ресурсы:** 1 Senior React Native Developer

### 1.1. Структура проекта

```bash
# Создаём структуру директорий
mkdir -p src/{components/{common,record,chart,article}
mkdir -p src/screens/{auth,records,stats,articles,settings}
mkdir -p src/{navigation,services,stores,hooks,utils,theme,types,config}
mkdir -p assets/{images,fonts,icons}
mkdir -p __tests__
```

### 1.2. Конфигурация приложения

**Файл:** `app.json`

```json
{
  "expo": {
    "name": "AlcoLog",
    "slug": "alcolog",
    "version": "1.0.0",
    "orientation": "portrait",
    "icon": "./assets/icons/icon.png",
    "scheme": "alcolog",
    "userInterfaceStyle": "automatic",
    "splash": {
      "image": "./assets/images/splash.png",
      "resizeMode": "contain",
      "backgroundColor": "#4CAF50"
    },
    "assetBundlePatterns": [
      "**/*"
    ],
    "ios": {
      "bundleIdentifier": "com.alcolog.app",
      "buildNumber": "1",
      "supportsTablet": false,
      "infoPlist": {
        "NSFaceIDUsageDescription": "Использовать Face ID для быстрого входа"
      }
    },
    "android": {
      "package": "com.alcolog.app",
      "versionCode": "1",
      "permissions": [
        "INTERNET",
        "RECEIVE_BOOT_COMPLETED",
        "VIBRATE",
        "USE_EXTR_MEDIATOR",
        "SCHEDULE_EXACT_ALARM"
      ]
    },
    "plugins": [
      [
        "expo-splash-screen",
        {
          "image": "./assets/images/splash.png",
          "width": 1284,
          "height": 2778,
          "backgroundColor": "#4CAF50"
        }
      ],
      [
        "expo-status-bar",
        {
          " translucent": false,
          "style": "dark"
        }
      ],
      [
        "expo-updates",
        {
          "url": "https://u.expo.dev/alclog"
        }
      ],
      [
        "@react-native-firebase/app",
        {
          "config_file": "./google-services.json"
        }
      ],
      [
        "@react-native-firebase/messaging",
        {
          "permissions": [
            "receive",
            "common"
          ]
        }
      ],
      [
        "expo-secure-store",
        {
          "faceIDPermission": "Разрешить использование Face ID для входа?"
        }
      ]
    ]
  }
}
```

### 1.3. Тема оформления

**Файл:** `src/theme/colors.ts`

```typescript
export const Colors = {
  // Primary colors
  primary: '#4CAF50',
  primaryDark: '#388E3C',
  primaryLight: '#81C784',
  
  // Accent colors
  accent: '#FF5722',
  accentLight: '#FF8A65',
  
  // Status colors
  success: '#4CAF50',
  warning: '#FFC107',
  error: '#F44336',
  info: '#2196F3',
  
  // Sobriety colors
  sober: '#4CAF50',
  drinking: '#FF9800',
  neutral: '#9E9E9E',
  
  // Background
  background: '#FFFFFF',
  backgroundDark: '#121212',
  surface: '#F5F5F5',
  surfaceDark: '#1E1E1E',
  
  // Text
  text: '#212121',
  textSecondary: '#757575',
  textLight: '#FFFFFF',
  textDark: '#BDBDBD',
  
  // Chart colors
  chart: [
    '#4CAF50', // Sober days
    '#FF9800', // Drinking days
    '#2196F3', // Trend line
    '#9C27B0', // Secondary
    '#FF5722', // Accent
  ],
  
  // UI
  border: '#E0E0E0',
  divider: '#BDBDBD',
  shadow: 'rgba(0, 0, 0, 0.1)',
};
```

### 1.4. API клиент

**Файл:** `src/services/api/client.ts`

```typescript
import axios, { AxiosInstance, AxiosError } from 'axios';
import AsyncStorage from '@react-native-async-storage/async-storage';
import { NetInfo } from '@react-native-community/netinfo';
import { Platform } from 'react-native';

// Типы
interface ApiError {
  detail: string;
  error_code?: string;
}

interface RefreshTokensResponse {
  access_token: string;
  refresh_token: string;
  expires_in: number;
}

// Конфигурация API
const API_BASE_URL = __DEV__ 
  ? 'http://localhost:8000/api/v1'
  : 'https://api.alcolog.com/api/v1';

class ApiClient {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: API_BASE_URL,
      timeout: 15000,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    this.setupInterceptors();
  }

  private setupInterceptors() {
    // Request interceptor
    this.client.interceptors.request.use(
      async (config) => {
        const token = await AsyncStorage.getItem('access_token');
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        
        // Добавляем информацию о приложении
        config.headers['X-Client-Platform'] = Platform.OS;
        config.headers['X-App-Version'] = '1.0.0';
        
        return config;
      },
      (error) => Promise.reject(error)
    );

    // Response interceptor - обработка ошибок и обновление токенов
    this.client.interceptors.response.use(
      (response) => response,
      async (error) => {
        const originalRequest = error.config;

        // Если ошибка 401 и есть refresh токен
        if (error.response?.status === 401 && !originalRequest._retry) {
          const refreshToken = await AsyncStorage.getItem('refresh_token');
          
          if (refreshToken) {
            try {
              // Обновляем токены
              const response = await this.client.post<RefreshTokensResponse>(
                '/auth/refresh',
                { refresh_token: refreshToken }
              );

              // Сохраняем новые токены
              await AsyncStorage.setItem('access_token', response.data.access_token);
              await AsyncStorage.setItem('refresh_token', response.data.refresh_token);

              // Повторяем оригинальный запрос
              originalRequest._retry = true;
              originalRequest.headers.Authorization = 
                `Bearer ${response.data.access_token}`;

              return this.client(originalRequest);
            } catch (refreshError) {
              // Не удалось обновить - очищаем токены
              await AsyncStorage.multiRemove(['access_token', 'refresh_token']);
              
              // TODO: перенаправить на экран логина
              console.error('Failed to refresh token:', refreshError);
            }
          }
        }

        return Promise.reject(error);
      }
    );
  }

  // Generic GET
  async get<T>(url: string, params?: any): Promise<T> {
    try {
      const response = await this.client.get<T>(url, { params });
      return response.data;
    } catch (error) {
      throw this.handleError(error);
    }
  }

  // Generic POST
  async post<T>(url: string, data?: any): Promise<T> {
    try {
      const response = await this.client.post<T>(url, data);
      return response.data;
    } catch (error) {
      throw this.handleError(error);
    }
  }

  // Generic PUT
  async put<T>(url: string, data?: any): Promise<T> {
    try {
      const response = await this.client.put<T>(url, data);
      return response.data;
    } catch (error) {
      throw this.handleError(error);
    }
  }

  // Generic DELETE
  async delete<T>(url: string): Promise<T> {
    try {
      const response = await this.client.delete<T>(url);
      return response.data;
    } catch (error) {
      throw this.handleError(error);
    }
  }

  // Проверка интернет соединения
  async isOnline(): Promise<boolean> {
    try {
      const state = await NetInfo.fetch();
      return state.isConnected && state.isInternetReachable;
    } catch (error) {
      return false;
    }
  }

  // Обработка ошибок
  private handleError(error: any): Error {
    if (axios.isAxiosError(error)) {
      const axiosError = error as AxiosError<ApiError>;
      
      if (axiosError.response) {
        const apiError = axiosError.response.data as ApiError;
        return new Error(apiError.detail || 'API Error');
      } else if (axiosError.request) {
        return new Error('Network error. Please check your connection.');
      } else {
        return new Error('An unexpected error occurred');
      }
    }
    
    return error;
  }
}

// Экспорт синглтона
export const apiClient = new ApiClient();
```

### 1.5. Zustand store для пользователя

**Файл:** `src/stores/userStore.ts`

```typescript
import { create } from 'zustand';
import { persist, createJSONStorage } from 'zustand/middleware';
import AsyncStorage from '@react-native-async-storage/async-storage';
import { apiClient } from '../services/api/client';
import { ApiError } from '../types/api';

interface User {
  id: string;
  anonymousId: string;
  email?: string;
  isAnonymous: boolean;
  preferences: Record<string, any>;
  totalRecords: number;
  soberDaysCount: number;
  currentStreak: number;
  longestStreak: number;
  createdAt: string;
  updatedAt: string;
}

interface AuthTokens {
  access_token: string;
  refresh_token: string;
  expires_in: number;
}

interface UserState {
  user: User | null;
  isLoading: boolean;
  error: string | null;
  isAuthenticated: boolean;
  
  // Actions
  anonymousLogin: () => Promise<void>;
  emailLogin: (email: string, password: string) => Promise<void>;
  register: (email: string, password: string) => Promise<void>;
  logout: () => Promise<void>;
  updateUser: (data: Partial<User>) => Promise<void>;
  refreshUser: () => Promise<void>;
  clearError: () => void;
}

export const useUserStore = create<UserState>()(
  persist(
    (set, get) => ({
      user: null,
      isLoading: false,
      error: null,
      isAuthenticated: false,

      anonymousLogin: async () => {
        set({ isLoading: true, error: null });
        
        try {
          const response = await apiClient.post<{ 
            user: User; 
            access_token: string; 
            refresh_token: string;
          }>('/auth/login', {});

          // Сохраняем токены
          await AsyncStorage.setItem('access_token', response.access_token);
          await AsyncStorage.setItem('refresh_token', response.refresh_token);

          set({
            user: response.user,
            isAuthenticated: true,
            isLoading: false,
          });
        } catch (error) {
          set({
            error: error instanceof Error ? error.message : 'Login failed',
            isLoading: false,
          });
          throw error;
        }
      },

      emailLogin: async (email: string, password: string) => {
        set({ isLoading: true, error: null });
        
        try {
          const response = await apiClient.post<{ 
            user: User; 
            access_token: string; 
            refresh_token: string;
          }>('/auth/login', { 
            email, 
            password,
            anonymous_id: null,
          });

          await AsyncStorage.setItem('access_token', response.access_token);
          await AsyncStorage.setItem('refresh_token', response.refresh_token);

          set({
            user: response.user,
            isAuthenticated: true,
            isLoading: false,
          });
        } catch (error) {
          set({
            error: error instanceof Error ? error.message : 'Login failed',
            isLoading: false,
          });
          throw error;
        }
      },

      register: async (email: string, password: string) => {
        set({ isLoading: true, error: null });
        
        try {
          const response = await apiClient.post<{ 
            user: User; 
            access_token: string; 
            refresh_token: string; 
          }>('/auth/register', { 
            email, 
            password,
          });

          await AsyncStorage.setItem('access_token', response.access_token);
          await AsyncStorage.setItem('refresh_token', response.refresh_token);

          set({
            user: response.user,
            isAuthenticated: true,
            isLoading: false,
          });
        } catch (error) {
          set({
            error: error instanceof Error ? error.message : 'Registration failed',
            isLoading: false,
          });
          throw error;
        }
      },

      logout: async () => {
        set({ isLoading: true });
        
        try {
          await apiClient.post('/auth/logout', {
            refresh_token: await AsyncStorage.getItem('refresh_token'),
          });

          await AsyncStorage.multiRemove([
            'access_token',
            'refresh_token',
            'user_data',
          ]);

          set({
            user: null,
            isAuthenticated: false,
            isLoading: false,
          });
        } catch (error) {
          // Даже если ошибка, очищаем локальные данные
          await AsyncStorage.multiRemove([
            'access_token',
            'refresh_token',
          ]);
          
          set({
            user: null,
            isAuthenticated: false,
            isLoading: false,
          });
        }
      },

      updateUser: async (data: Partial<User>) => {
        set({ isLoading: true });
        
        try {
          const response = await apiClient.put<User>('/users/me', data);
          
          set((state) => ({
            user: state.user ? { ...state.user, ...response } : null,
            isLoading: false,
          }));
        } catch (error) {
          set({
            error: error instanceof Error ? error.message : 'Update failed',
            isLoading: false,
          });
          throw error;
        }
      },

      refreshUser: async () => {
        if (!get().isAuthenticated) return;

        try {
          const user = await apiClient.get<User>('/users/me');
          
          set((state) => ({
            user: state.user ? { ...state.user, ...user } : null,
          }));
        } catch (error) {
          console.error('Failed to refresh user:', error);
        }
      },

      clearError: () => set({ error: null }),
    }),
    {
      name: 'user-storage',
      storage: createJSONStorage(() => AsyncStorage),
    }
  )
);
```

### 1.6. Навигация

**Файл:** `src/navigation/types.ts`

```typescript
export type RootStackParamList = 
  | 'Auth'
  | 'Main';

export type AuthStackParamList =
  | 'Welcome'
  | 'Login'
  | 'Register';

export type MainStackParamList =
  | 'Today'
  | 'History'
  | 'Stats'
  | 'Articles'
  | 'Settings'
  | 'ArticleDetail';
```

**Файл:** `src/navigation/AuthNavigator.tsx`

```typescript
import { createNativeStackNavigator } from '@react-navigation/native-stack';
import { NavigationContainer } from '@react-navigation/native';
import { createNativeStackNavigator } from '@react-navigation/native-stack';
import { WelcomeScreen } from '../screens/Auth/WelcomeScreen';
import { LoginScreen } from '../screens/Auth/LoginScreen';
import { RegisterScreen } from '../screens/Auth/RegisterScreen';
import { AuthStackParamList } from './types';

const AuthStack = createNativeStackNavigator<AuthStackParamList>();

export function AuthNavigator() {
  return (
    <NavigationContainer independent>
      <AuthStack.Navigator 
        initialRouteName="Welcome"
        screenOptions={{
          headerShown: false,
          animation: 'slide_from_right',
        }}
      >
        <AuthStack.Screen 
          name="Welcome" 
          component={WelcomeScreen}
          options={{ gestureEnabled: false }}
        />
        <AuthStack.Screen 
          name="Login" 
          component={LoginScreen}
        />
        <AuthStack.Screen 
          name="Register" 
          component={RegisterScreen}
        />
      </AuthStack.Navigator>
    </NavigationContainer>
  );
}
```

**Файл:** `src/navigation/MainNavigator.tsx`

```typescript
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
import { createNativeStackNavigator } from '@react-navigation/native-stack';
import { useTheme } from '@theme/hooks';
import { 
  HomeIcon, 
  HistoryIcon, 
  StatsIcon, 
  ArticleIcon, 
  SettingsIcon 
} from '../components/icons';
import { TodayScreen } from '../screens/Records/TodayScreen';
import { HistoryScreen } from '../screens/Records/HistoryScreen';
import { StatsScreen } from '../screens/Stats/StatsScreen';
import { ArticlesListScreen } from '../screens/Articles/ArticlesListScreen';
import { SettingsScreen } from '../screens/Settings/SettingsScreen';
import { MainStackParamList } from './types';

const Tab = createBottomTabNavigator();

function MainTabs() {
  return (
    <Tab.Navigator
      initialRouteName="Today"
      screenOptions={{
        headerShown: false,
      tabBarActiveTintColor: '#4CAF50',
        tabBarInactiveTintColor: '#9E9E9E',
        tabBarStyle: {
          backgroundColor: '#FFFFFF',
          borderTopWidth: 1,
          borderTopColor: '#E0E0E0',
        },
      }}
    >
      <Tab.Screen
        name="Today"
        component={TodayScreen}
        options={{
          tabBarLabel: 'Сегодня',
          tabBarIcon: ({ color }) => <HomeIcon color={color} />,
        }}
      />
      <Tab.Screen
        name="History"
        component={HistoryScreen}
        options={{
          tabBarLabel: 'История',
          tabBarIcon: ({ color }) => <HistoryIcon color={color} />,
        }}
      />
      <Tab.Screen
        name="Stats"
        component={StatsScreen}
        options={{
          tabBarLabel: 'Статистика',
          tabBarIcon: ({ color }) => <StatsIcon color={color} />,
        }}
      />
      <Tab.Screen
        name="Articles"
        component={ArticlesListScreen}
        options={{
          tabBarLabel: 'Статьи',
          tabBarIcon: ({ color }) => <ArticleIcon color={color} />,
        }}
      />
      <Tab.Screen
        name="Settings"
        component={SettingsScreen}
        options={{
          tabBarLabel: 'Настройки',
          tabBarIcon: ({ color }) => <SettingsIcon color={color} />,
        }}
      />
    </Tab.Navigator>
  );
}

export function MainNavigator() {
  return (
    <Tab.Navigator>
      <Tab.Screen name="Main" component={MainTabs} />
    </Tab.Navigator>
  );
}
```

**Файл:** `src/navigation/RootNavigator.tsx`

```typescript
import { NavigationContainer } from '@react-navigation/native';
import { useFlipper } from '@react-navigation/devtools';
import { AuthNavigator } from './AuthNavigator';
import { MainNavigator } from './MainNavigator';
import { useUserStore } from '../stores/userStore';
import { ActivityIndicator, View, Text } from 'react-native';

export function RootNavigator() {
  const isAuthenticated = useUserStore((state) => state.isAuthenticated);
  const isReady = true; // TODO: добавить проверку загрузки splash screen

  return (
    <NavigationContainer>
      <RootNavigator.Screen 
        name="Auth" 
        component={AuthNavigator}
      />
      <RootNavigator.Screen 
        name="Main" 
        component={MainNavigator}
        options={{ headerShown: false }}
      />
    </NavigationContainer>
  );
}
```

### ✅ Критерии приёмки этапа 1:

- [ ] Структура проекта создана
- [] TypeScript настроен
- [] Expo проект запускается (`expo start`)
- [] Навигация работает (Auth Stack + Main Tabs)
- [ ] Zustand store создан
- [ ] API клиент настроен
- [ ] Тема оформления определена
- [ ] Базовые компоненты созданы

---

## Этап 2: Аутентификация и навигация (Недели 3-4)

**Цель:** Реализовать экраны входа/регистрации и настроить навигацию  
**Срок:** 10-14 дней  
**Необходимые ресурсы:** 1 Senior React Native Developer + UI/UX Designer

### 2.1. Экран приветствия (Welcome Screen)

**Файл:** `src/screens/Auth/WelcomeScreen.tsx`

```typescript
import React, { useEffect } from 'react';
import { View, Text, StyleSheet, Pressable, Image, Animated } from 'react-native';
import { NativeModules, NativeEventEmitter } from 'react-native';
import { useNavigation } from '@react-navigation/native';
import { useUserStore } from '../../stores/userStore';
import { Colors } from '../../theme/colors';
import { Button } from '../../components/common/Button';
import { SafeAreaView } from 'react-native-safe-area-context';

const LOGO = require('../../assets/images/logo.png');

export const WelcomeScreen = () => {
  const navigation = useNavigation();
  const anonymousLogin = useUserStore((state) => state.anonymousLogin);
  const isLoading = useUserStore((state) => state.isLoading);

  const fadeAnim = useRef(new Animated.Value(0)).current;
  
  useEffect(() => {
    Animated.timing(
      fadeAnim,
      {
        toValue: 1,
        duration: 1000,
        useNativeDriver: true,
      },
      []
    ).start();
  }, []);

  const handleGetStarted = async () => {
    try {
      await anonymousLogin();
      navigation.replace('Main');
    } catch (error) {
      console.error('Anonymous login failed:', error);
    }
  };

  return (
    <SafeAreaView style={styles.container}>
      <View style={styles.content}>
        <Animated.View 
          style={{ opacity: fadeAnim }}
        >
          <Image source={LOGO} style={styles.logo} />
          
          <Text style={styles.title}>AlcoLog</Text>
          <Text style={styles.subtitle}>
            Отслеживайте употребление алкоголя и достигайте своих целей
          </Text>
          
          <View style={styles.features}>
            <FeatureItem 
              icon="✓" 
              title="Ежедневная отметка" 
              description="Отмечайте пил/не пил каждый день"
            />
            <FeatureItem 
              icon="📊" 
              title="Еженедельные отчёты" 
              description="Персонализированная аналитика"
            />
            <FeatureItem 
              icon="📚" 
              title="Мотивационные статьи" 
              description="Проверенный контент от экспертов"
            />
          </View>
        </Animated.View>

        <View style={styles.footer}>
          <Button
            title="Начать"
            onPress={handleGetStarted}
            loading={isLoading}
            style={styles.button}
          />
          <Text style={styles.terms}>
            Нажимая "Начать", вы соглашаетесь с Условиями использования
          </Text>
        </View>
      </View>
    </SafeAreaView>
  );
};

interface FeatureItemProps {
  icon: string;
  title: string;
  description: string;
}

function FeatureItem({ icon, title, description }: FeatureItemProps) {
  return (
    <View style={styles.feature}>
      <Text style={styles.featureIcon}>{icon}</Text>
      <View style={styles.featureContent}>
        <Text style={styles.featureTitle}>{title}</Text>
        <Text style={styles.featureDescription}>{description}</Text>
      </View>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: Colors.background,
  },
  content: {
    flex: 1,
    paddingHorizontal: 24,
    justifyContent: 'center',
  },
  logo: {
    width: 120,
    height: 120,
    alignSelf: 'center',
    marginBottom: 24,
  },
  title: {
    fontSize: 32,
    fontWeight: 'bold',
    color: Colors.text,
    textAlign: 'center',
    marginBottom: 8,
  },
  subtitle: {
    fontSize: 16,
    color: Colors.textSecondary,
    textAlign: 'center',
    marginBottom: 48,
  },
  features: {
    width: '100%',
    marginBottom: 48,
    gap: 24,
  },
  feature: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 16,
  },
  featureIcon: {
    fontSize: 32,
    width: 50,
    textAlign: 'center',
  },
  featureContent: {
    flex: 1,
  },
  featureTitle: {
    fontSize: 16,
    fontWeight: '600',
    color: Colors.text,
    marginBottom: 4,
  },
  featureDescription: {
    fontSize: 14,
    color: Colors.textSecondary,
  },
  footer: {
    width: '100%',
    gap: 16,
  },
  button: {
    marginBottom: 16,
  },
  terms: {
    fontSize: 12,
    color: Colors.textSecondary,
    textAlign: 'center',
  },
});
```

### 2.2. Экран входа (Login Screen)

**Файл:** `src/screens/Auth/LoginScreen.tsx`

```typescript
import React, { useState } from 'react';
import { 
  View, 
  Text, 
  TextInput, 
  TouchableOpacity, 
  StyleSheet, 
  KeyboardAvoidingView, 
  Platform,
  Alert,
} from 'react-native';
import { useNavigation } from '@react-navigation/native';
import { useUserStore } from '../../stores/userStore';
import { Colors } from '../../theme/colors';
import { Button } from '../../components/common/Button';
import { Input } from '../../components/common/Input';
import { SafeAreaView } from 'react-native-safe-area-context';

export const LoginScreen = () => {
  const navigation = useNavigation();
  const { emailLogin, isLoading } = useUserStore();
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');

  const handleLogin = async () => {
    if (!email || !password) {
      Alert.alert('Ошибка', 'Введите email и пароль');
      return;
    }

    try {
      await emailLogin(email, password);
      navigation.replace('Main');
    } catch (error) {
      Alert.alert(
        'Ошибка входа',
        error instanceof Error ? error.message : 'Неверный email или пароль'
      );
    }
  };

  const handleAnonymousLogin = async () => {
    try {
      const anonymousId = await useUserStore.getState().anonymousLogin();
      navigation.replace('Main');
    } catch (error) {
      Alert.alert('Ошибка', 'Не удалось войти. Попробуйте позже.');
    }
  };

  const navigateToRegister = () => {
    navigation.navigate('Register');
  };

  return (
    <SafeAreaView style={styles.container}>
      <KeyboardAvoidingView 
        behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
        style={styles.keyboardView}
      >
        <View style={styles.content}>
          <Text style={styles.title}>Вход</Text>
          <Text style={styles.subtitle}>
            Введите свои данные для входа
          </Text>

          <Input
            label="Email"
            placeholder="example@mail.com"
            value={email}
            onChangeText={setEmail}
            keyboardType="email-address"
            autoCapitalize="none"
            autoCorrect={false}
          />

          <Input
            label="Пароль"
            placeholder="Ваш пароль"
            value={password}
            onChangeText={setPassword}
            secureTextEntry
          />

          <Button
            title="Войти"
            onPress={handleLogin}
            loading={isLoading}
            style={styles.button}
          />

          <View style={styles.footer}>
            <TouchableOpacity onPress={navigateToRegister}>
              <Text style={styles.link}>
                Нет аккаунта? Зарегистрироваться
              </Text>
            </TouchableOpacity>

            <TouchableOpacity onPress={handleAnonymousLogin}>
              <Text style={styles.link}>
                Продолжить как гость
              </Text>
            </TouchableOpacity>
          </View>
        </View>
      </KeyboardAvoidingView>
    </SafeAreaView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: Colors.background,
    paddingHorizontal: 24,
  },
  keyboardView: {
    flex: 1,
    justifyContent: 'center',
  },
  content: {
    width: '100%',
    gap: 16,
  },
  title: {
    fontSize: 28,
    fontWeight: 'bold',
    color: Colors.text,
    marginBottom: 8,
  },
  subtitle: {
    fontSize: 14,
    color: Colors.textSecondary,
    marginBottom: 32,
  },
  button: {
    marginTop: 8,
  },
  footer: {
    width: '100%',
    gap: 16,
    alignItems: 'center',
    marginTop: 16,
  },
  link: {
    fontSize: 14,
    color: Colors.primary,
    fontWeight: '600',
  },
});
```

### 2.3. Экран регистрации (Register Screen)

**Файл:** `src/screens/Auth/RegisterScreen.tsx`

```typescript
import React, { useState } from 'react';
import { 
  View, 
  Text, 
  TextInput, 
  TouchableOpacity, 
  StyleSheet, 
  KeyboardAvoidingView, 
  Platform,
  Alert,
} from 'react-native';
import { useNavigation } from '@react-navigation/native';
import { useUserStore } from '../../stores/userStore';
import { Colors } from '../../theme/colors';
import { Button } from '../../components/common/Button';
import { Input } from '../../components/common/Input';
import { SafeAreaView } from 'react-native-safe-area-context';
import * as yup from 'yup';

const registerSchema = yup.object().shape({
  email: yup.string().email('Неверный формат email').required('Обязательно'),
  password: yup.string()
    .min(8, 'Пароль должен содержать минимум 8 символов')
    .required('Обязательно'),
  confirmPassword: yup.string()
    .oneOf([yup.ref('password')], 'Пароли должны совпадать')
    .required('Обязательно'),
});

export const RegisterScreen = () => {
  const navigation = useNavigation();
  const { register, isLoading } = useUserStore();
  
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');

  const handleRegister = async () => {
    try {
      await registerSchema.validate({ email, password, confirmPassword });
      
      await register(email, password);
      navigation.replace('Main');
    } catch (error) {
      if (error instanceof Error) {
        Alert.alert('Ошибка регистрации', error.message);
      } else {
        Alert.alert('Ошибка', 'Не удалось зарегистрироваться. Попробуйте позже.');
      }
    }
  };

  const navigateToLogin = () => {
    navigation.goBack();
  };

  return (
    <SafeAreaView style={styles.container}>
      <KeyboardAvoidingView 
        behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
        style={styles.keyboardView}
      >
        <View style={styles.content}>
          <Text style={styles.title}>Регистрация</Text>
          <Text style={styles.subtitle}>
            Создайте аккаунт для расширенных возможностей
          </Text>

          <Input
            label="Email"
            placeholder="example@mail.com"
            value={email}
            onChangeText={setEmail}
            keyboardType="email-address"
            autoCapitalize="none"
            autoCorrect={false}
          />

          <Input
            label="Пароль"
            placeholder="Минимум 8 символов"
            value={password}
            onChangeText={setPassword}
            secureTextEntry
          />

          <Input
            label="Подтверждение пароля"
            placeholder="Повторите пароль"
            value={confirmPassword}
            onChangeText={setConfirmPassword}
            secureTextEntry
          />

          <Button
            title="Зарегистрироваться"
            onPress={handleRegister}
            loading={isLoading}
            style={styles.button}
          />

          <View style={styles.footer}>
            <Text style={styles.loginText}>
              Уже есть аккаунт?
            </Text>
            <TouchableOpacity onPress={navigateToLogin}>
              <Text style={styles.link}>Войти</Text>
            </TouchableOpacity>
          </View>
        </View>
      </KeyboardAvoidingView>
    </SafeAreaView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: Colors.background,
    paddingHorizontal: 24,
  },
  keyboardView: {
    flex: 1,
    justifyContent: 'center',
  },
  content: {
    width: '100%',
    gap: 16,
  },
  title: {
    fontSize: 28,
    fontWeight: 'bold',
    color: Colors.text,
    marginBottom: 8,
  },
  subtitle: {
    fontSize: 14,
    color: Colors.textSecondary,
    marginBottom: 32,
  },
  button: {
    marginTop: 8,
  },
  footer: {
    alignItems: 'center',
    gap: 4,
  },
  loginText: {
    fontSize: 14,
    color: Colors.textSecondary,
  },
  link: {
    fontSize: 14,
    color: Colors.primary,
    fontWeight: '600',
  },
});
```

### 2.4. Общие UI компоненты

#### Button Component

**Файл:** `src/components/common/Button.tsx`

```typescript
import React from 'react';
import { 
  View, 
  Text, 
  TouchableOpacity, 
  ActivityIndicator, 
  StyleSheet, 
  ViewStyle, 
  TextStyle, 
  TouchableOpacityProps, 
} from 'react-native';
import { Colors } from '../../theme/colors';

interface ButtonProps extends TouchableOpacityProps {
  title: string;
  onPress: () => void;
  loading?: boolean;
  disabled?: boolean;
  variant?: 'primary' | 'secondary' | 'outline' | 'text';
  size?: 'small' | 'medium' | 'large';
  style?: ViewStyle;
  textStyle?: TextStyle;
}

export const Button: React.FC<ButtonProps> = ({
  title,
  onPress,
  loading = false,
  disabled = false,
  variant = 'primary',
  size = 'medium',
  style,
  textStyle,
}) => {
  return (
    <TouchableOpacity
      onPress={onPress}
      disabled={disabled || loading}
      style={[
        styles.button,
        styles[variant],
        styles[size],
        disabled && styles.disabled,
        style,
      ]}
    >
      {loading ? (
        <ActivityIndicator 
          color={variant === 'primary' ? '#FFFFFF' : Colors.primary} 
          size="small"
        />
      ) : (
        <Text 
          style={[
            styles.text, 
          styles[variant], 
          styles[size],
          disabled && styles.textDisabled,
          textStyle,
        ]}
        >
          {title}
        </Text>
      )}
    </TouchableOpacity>
  );
};

const styles = StyleSheet.create({
  button: {
    borderRadius: 8,
    alignItems: 'center',
    justifyContent: 'center',
    overflow: 'hidden',
  },
  text: {
    fontWeight: '600',
    textTransform: 'uppercase',
  },
  
  // Variants
  primary: {
    backgroundColor: Colors.primary,
  },
  secondary: {
    backgroundColor: 'transparent',
    borderWidth: 1,
    borderColor: Colors.primary,
  },
  outline: {
    backgroundColor: 'transparent',
    borderWidth: 1,
    borderColor: Colors.primary,
  },
  text: {
    color: Colors.primary,
  },
  
  // Sizes
  small: {
    paddingHorizontal: 16,
    paddingVertical: 8,
    fontSize: 12,
    height: 32,
  },
  medium: {
    paddingHorizontal: 24,
    paddingVertical: 12,
    fontSize: 14,
    height: 44,
  },
  large: {
    paddingHorizontal: 32,
    paddingVertical: 16,
    fontSize: 16,
    height: 52,
  },
  
  // Text colors
  primary: {
    color: '#FFFFFF',
  },
  secondary: {
    color: Colors.primary,
  },
  text: {
    color: Colors.primary,
  },
  
  // States
  disabled: {
    opacity: 0.5,
  },
  textDisabled: {
    color: Colors.textDisabled,
  },
});
```

#### Input Component

**Файл:** `src/components/common/Input.tsx`

```typescript
import React from 'react';
import { 
  View, 
  Text, 
  TextInput, 
  TextInputProps, 
  StyleSheet, 
  ViewStyle, 
  TextStyle,
} from 'react-native';
import { Colors } from '../../theme/colors';

interface InputProps extends TextInputProps {
  label?: string;
  error?: string;
  containerStyle?: ViewStyle;
  inputStyle?: TextStyle;
}

export const Input: React.FC<InputProps> = ({
  label,
  error,
  containerStyle,
  inputStyle,
  ...textInputProps
}) => {
  return (
    <View style={[styles.container, containerStyle]}>
      {label && <Text style={styles.label}>{label}</Text>}
      <TextInput
        style={[
          styles.input,
          error && styles.inputError,
          inputStyle,
        ]}
        placeholderTextColor={Colors.textDisabled}
        {...textInputProps}
      />
      {error && <Text style={styles.error}>{error}</Text>}
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    marginBottom: 16,
  },
  label: {
    fontSize: 14,
    fontWeight: '600',
    color: Colors.text,
    marginBottom: 8,
  },
  input: {
    borderWidth: 1,
    borderColor: Colors.border,
    borderRadius: 8,
    paddingHorizontal: 16,
    paddingVertical: 12,
    fontSize: 16,
    color: Colors.text,
    backgroundColor: Colors.surface,
  },
  inputError: {
    borderColor: Colors.error,
  },
  error: {
    fontSize: 12,
    color: Colors.error,
    marginTop: 4,
  },
});
```

#### Card Component

**Файл:** `src/components/common/Card.tsx`

```typescript
import React from 'react';
import { 
  View, 
  ViewStyle, 
  StyleSheet, 
} from 'react-native';
import { Colors } from '../../theme/colors';

interface CardProps {
  children: React.ReactNode;
  style?: ViewStyle;
  variant?: 'default' | 'outlined' | 'elevated';
}

export const Card: React.FC<CardProps> = ({ 
  children, 
  style, 
  variant = 'default' 
}) => {
  return (
    <View 
      style={[
        styles.card,
        styles[variant],
        style,
      ]}
    >
      {children}
    </View>
  );
};

const styles = StyleSheet.create({
  card: {
    backgroundColor: Colors.surface,
    borderRadius: 12,
    padding: 16,
    marginBottom: 16,
    borderWidth: 1,
    borderColor: Colors.border,
  },
  outlined: {
    backgroundColor: 'transparent',
    borderWidth: 2,
  },
  elevated: {
    elevation: 4,
    shadowColor: Colors.shadow,
  },
});
```

### ✅ Критерии приёмки этапа 2:

- [ ] Экран приветствия отображается корректно
- [ ] Экран входа работает с валидацией
- [ ] Экран регистрации работает с валидацией
- [ ] Переход между экранами работает
- [ ] Компоненты Button, Input, Card созданы
- [ ] Zustand store работает
- [ ] API клиент интегрирован
- [ ] Навигация настроена

---

## Этап 3: Ежедневная отметка и CRUD (Недели 5-6)

**Цель:** Реализовать основную функциональность — ежедневную отметку (пил/не пил)  
**Сервис:** 10-14 дней  
**Необходимые ресурсы:** 1 Senior React Native Developer

### 3.1. Экран сегодняшнего дня (Today Screen)

**Файл:** `src/screens/Records/TodayScreen.tsx`

```typescript
import React, { useState } from 'react';
import { 
  View, 
  Text, 
  StyleSheet, 
  TouchableOpacity, 
  Animated, 
  Platform,
  Alert,
} from 'react-native';
import { useMutation, useQuery } from '@tanstack/react-query';
import { format, addDays, isToday, isPast } from 'date-fns';
import { apiClient } from '../../services/api/client';
import { useRecordsStore } from '../../stores/recordsStore';
import { useUserStore } from '../../stores/userStore';
import { Colors } from '../../theme/colors';
import { Button } from '../../components/common/Button';
import { Card } from '../../components/common/Card';

interface AlcoholRecord {
  id: string;
  date: string;
  consumed: boolean;
  notes?: string;
  mood?: string;
  energyLevel?: number;
}

export const TodayScreen = () => {
  const user = useUserStore((state) => state.user);
  const { todayRecord, setTodayRecord } = useRecordsStore();
  const [notes, setNotes] = useState('');
  
  const today = new Date();
  const formattedDate = format(today, 'yyyy-MM-dd');
  const isRecordedToday = !!todayRecord;

  // Создание записи
  const createMutation = useMutation({
    mutationFn: (data: any) => apiClient.post('/records', data),
    onSuccess: (data) => {
      setTodayRecord({
        id: data.id,
        date: data.date,
        consumed: data.consumed,
        notes: data.notes,
        mood: data.mood,
        energyLevel: data.energy_level,
      });
    },
  });

  // Обновление записи
  const updateMutation = useMutation({
    mutationFn: ({ id, ...data }: any) => apiClient.put(`/records/${id}`, data),
    onSuccess: (data) => {
      setTodayRecord(data);
    },
  });

  const handleRecord = (consumed: boolean) => {
    if (notes.trim()) {
      createMutation.mutate({
        date: formattedDate,
        consumed,
        notes: notes.trim(),
        mood: 'normal',
      });
    } else {
      createMutation.mutate({
        date: formattedDate,
        consumed,
      });
    }
  };

  const handleUndo = () => {
    Alert.alert(
      'Отмена записи',
      'Вы уверены, что хотите удалить запись за сегодня?',
      [
        { text: 'Да, удалить', style: 'destructive' },
        { text: 'Отмена', style: 'cancel' },
      ],
      [{ 
        text: 'Да, удалить', 
        onPress: () => {
          // TODO: добавить delete мутацию
          setTodayRecord(null);
        }
      }]
    );
  };

  return (
    <View style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.date}>
          {format(today, 'EEEE, d MMMM', { locale: 'ru' })}
        </Text>
        <Text style={styles.subtitle}>
          {format(today, 'EEEEEE', { locale: 'ru' })}
        </Text>
      </View>

      {!isRecordedToday ? (
        <View style={styles.noRecord}>
          <Text style={styles.noRecordText}>
            Вы ещё не сделали отметку на сегодня
          </Text>
          
          <View style={styles.buttons}>
            <Button
              title="Я сегодня пил"
              onPress={() => handleRecord(true)}
              variant="secondary"
              style={styles.buttonLeft}
            />
            <Button
              title="Я сегодня не пил"
              onPress={() => handleRecord(false)}
              variant="primary"
              style={styles.buttonRight}
            />
          </View>

          <TextInput
            placeholder="Добавить заметку (опционально)"
            value={notes}
            onChangeText={setNotes}
            style={styles.notesInput}
            multiline
          />
        </View>
      ) : (
        <View style={styles.recorded}>
          <Card variant={todayRecord.consumed ? 'drinking' : 'sober'}>
            <View style={styles.recordedContent}>
              <Text style={[
                styles.recordedStatus,
                { color: todayRecord.consumed ? Colors.drinking : Colors.sober }
              ]}>
                {todayRecord.consumed ? 'Вы сегодня пили' : 'Сегодня без алкоголя!'}
              </Text>
              
              {todayRecord.notes && (
                <Text style={styles.recordedNotes}>
                  Заметка: {todayRecord.notes}
                </Text>
              )}
              
              {todayRecord.mood && (
                <Text style={styles.recordedMood}>
                  Настроение: {todayRecord.mood}
                </Text>
              )}
            </View>

            <Button
              title="Изменить"
              onPress={() => {
                Alert.alert(
                  'Изменить запись',
                  'Выберите новое значение:',
                  [
                    { text: 'Я сегодня пил', onPress: () => handleRecord(true) },
                    { text: 'Я сегодня не пил', onPress: () => handleRecord(false) },
                    { text: 'Отмена', style: 'cancel' },
                  ]
                );
              }}
              variant="outline"
              style={styles.changeButton}
            />
          </Card>
        </View>
      )}
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: Colors.background,
    paddingHorizontal: 24,
    paddingTop: 24,
  },
  header: {
    marginBottom: 24,
  },
  date: {
    fontSize: 32,
    fontWeight: 'bold',
    color: Colors.text,
  },
  subtitle: {
    fontSize: 14,
    color: Colors.textSecondary,
  },
  noRecord: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
  },
  noRecordText: {
    fontSize: 18,
    color: Colors.textSecondary,
    marginBottom: 32,
    textAlign: 'center',
  },
  buttons: {
    flexDirection: 'row',
    gap: 16,
    width: '100%',
  },
  buttonLeft: {
    flex: 1,
  },
  buttonRight: {
    flex: 1,
  },
  notesInput: {
    borderWidth: 1,
    borderColor: Colors.border,
    borderRadius: 8,
    paddingHorizontal: 16,
    paddingVertical: 12,
    marginTop: 16,
    fontSize: 16,
    color: Colors.text,
    backgroundColor: Colors.surface,
    textAlignVertical: 'top',
    minHeight: 80,
  },
  recorded: {
    justifyContent: 'center',
  },
  recordedContent: {
    gap: 8,
  },
  recordedStatus: {
    fontSize: 24,
    fontWeight: 'bold',
    textAlign: 'center',
  },
  recordedNotes: {
    fontSize: 16,
    color: Colors.textSecondary,
  },
  recordedMood: {
    fontSize: 14,
    color: Colors.textSecondary,
    fontStyle: 'italic',
  },
  changeButton: {
    marginTop: 16,
  },
  
  // Card variants
  drinking: {
    backgroundColor: '#FFEBEE',
    borderColor: '#FFCDD2',
  },
  sober: {
    backgroundColor: '#E8F5E9',
    borderColor: '#C8E6C9',
  },
});
```

### 3.2. Store для записей

**Файл:** `src/stores/recordsStore.ts`

```typescript
import { create } from 'zustand';
import { persist, createJSONStorage } from 'zustand/middleware';
import AsyncStorage from '@react-native-async-storage/async-storage';
import { apiClient } from '../services/api/client';
import type { AlcoholRecord } from '../types/models';

interface RecordsState {
  todayRecord: AlcoholRecord | null;
  records: AlcoholRecord[];
  isLoading: boolean;
  error: string | null;
  
  // Actions
  fetchRecords: (startDate: string, endDate: string) => Promise<void>;
  setTodayRecord: (record: AlcoholRecord | null) => void;
  clearRecords: () => void;
  createRecord: (data: any) => Promise<void>;
  updateRecord: (id: string, data: any) => Promise<void>;
  deleteRecord: (id: string) => Promise<void>;
}

export const useRecordsStore = create<RecordsState>()(
  persist(
    (set, get) => ({
      todayRecord: null,
      records: [],
      isLoading: false,
      error: null,

      fetchRecords: async (startDate: string, endDate: string) => {
        set({ isLoading: true });
        
        try {
          const response = await apiClient.get<{ 
            records: AlcoholRecord[]; 
            total: number;
            sober_days: number;
            drinking_days: number;
          }>('/records', { 
            params: { 
              start_date: startDate, 
              end_date: endDate 
            } 
          });

          set({
            records: response.records,
            isLoading: false,
          });
        } catch (error) {
          set({
            error: error instanceof Error ? error.message : 'Failed to fetch records',
            isLoading: false,
          });
          throw error;
        }
      },

      setTodayRecord: (record) => {
        set({ todayRecord: record });
      },

      clearRecords: () => {
        set({ records: [] });
      },

      createRecord: async (data: any) => {
        set({ isLoading: true });
        
        try {
          const response = await apiClient.post<AlcoholRecord>(
            '/records',
            data
          );

          // Если созданная запись на сегодня, обновляем todayRecord
          const recordDate = new Date(response.date);
          const today = new Date();
          
          if (recordDate.toDateString() === today.toDateString()) {
            set({ todayRecord: response });
          }

          set({ isLoading: false });
        } catch (error) {
          set({
            error: error instanceof Error ? error.message : 'Failed to create record',
            isLoading: false,
          });
          throw error;
        }
      },

      updateRecord: async (id: string, data: any) => {
        set({ isLoading: true });
        
        try {
          const response = await apiClient.put<AlcoholRecord>(
            `/records/${id}`,
            data
          );

          set((state) => ({
            todayRecord: state.todayRecord?.id === id 
              ? { ...state.todayRecord, ...response }
              : state.todayRecord,
            records: state.records.map(r => 
              r.id === id ? { ...r, ...response } : r
            ),
            isLoading: false,
          }));
        } catch (error) {
          set({
            error: error instanceof Error ? error.message : 'Failed to update record',
            isLoading: false,
          });
          throw error;
        }
      },

      deleteRecord: async (id: string) => {
        set({ isLoading: true });
        
        try {
          await apiClient.delete(`/records/${id}`);
          
          set((state) => ({
            records: state.records.filter(r => r.id !== id),
            isLoading: false,
          }));

          if (state.todayRecord?.id === id) {
            set({ todayRecord: null });
          }
        } catch (error) {
          set({
            error: error instanceof Error ? error.message : 'Failed to delete record',
            isLoading: false,
          });
          throw error;
        }
      },
    }),
    {
      name: 'records-storage',
      storage: createJSONStorage(() => AsyncStorage),
    }
  )
);
```

### ✅ Критерии приёмки этапа 3:

- [ ] Экран сегодняшнего дня работает
- [ ] Кнопки "Я пил" / "Я не пил" создают записи
- [ ] Добавление заметок работает
- [ ] Отображение уже созданной записи
- [ ] Изменение записи работает
- [ ] Удаление записи работает
- [ ] Store для записей работает
- [ ] API интеграция работает

---

## Этап 4: История и статистика (Недели 7-8)

**Цель:** Реализовать экраны истории и статистики  
**Срок:** 10-14 дней  
**Необходимые ресурсы:** 1 Senior React Native Developer + UI/UX Designer

### Ключевые задачи:
- [ ] **HistoryScreen** с календарным видом
- [ ] **RecordCalendar** компонент  
- [ ] **StatsScreen** с графиками
- [ ] Pull-to-refresh

### ✅ Критерии:
- [ ] Экран истории работает
- [ ] Календарь отображает записи

---

## Этап 5: Статьи и отчёты (Недели 9-10)

**Цель:** Экраны статей и еженедельные отчёты  
**Срок:** 10-14 дней

### Ключевые задачи:
- [ ] **ArticlesListScreen** с категориями
- [ ] **WeeklyReportScreen** с мотивацией

### ✅ Критерии:
- [ ] Список статей работает
- [ ] Еженедельный отчёт генерируется

---

## Этап 6: Push-уведомления (Неделя 11)

**Цель:** Настроить Firebase Cloud Messaging  
**Срок:** 7 дней

### Ключевые задачи:
- [ ] Firebase настройка
- [ ] **PushNotificationService** класс
- [ ] FCM токен и обработка push

### ✅ Критерии:
- [ ] Push-уведомления получаются

---

## Этап 7: Offline режим (Неделя 12)

**Цель:** Работа без интернета  
**Срок:** 7 дней

### Ключевые задачи:
- [ ] **OfflineSyncService**
- [ ] Проверка интернета
- [ ] Синхронизация

### ✅ Критерии:
- [ ] Офлайн работает

---

## Этап 8: Полировка MVP (Недели 13-14)

**Цель:** Оптимизация UX  
**Срок:** 10-14 дней

### Ключевые задачи:
- [ ] **SettingsScreen**
- [ ] Анимации
- [ ] Dark Mode

### ✅ Критерии:
- [ ] UX оптимизирован

---

## Этап 9: Тестирование и релиз (Недели 15-16)

**Цель:** Публикация в сторы  
**Срок:** 10-14 дней

### Ключевые задачи:
- [ ] E2E тесты (Detox)
- [ ] Билды (EAS Build)
- [ ] Сабмит в сторы

### ✅ Критерии:
- [ ] Приложение в сторах

---

## Чек-лист MVP

- [ ] Регистрация
- [ ] Ежедневная отметка
- [ ] История 7-30 дней
- [ ] Еженедельный отчёт
- [ ] Статьи
- [ ] Push-уведомления
- [ ] Работает офлайн

---

## Бюджет

**Разработка:** $34,000-55,000  
**Эксплуатация:** $31-72/месяц  
**Окупаемость:** 24-36 месяцев

---

*End of Frontend Development Plan*
