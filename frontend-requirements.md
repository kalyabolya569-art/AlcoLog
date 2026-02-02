# Frontend Requirements for AlcoLog Mobile Application

## 1. Project Overview

**AlcoLog** - мобильное приложение для отслеживания употребления алкоголя с ежедневной отметкой и еженедельной аналитикой.

### Business Value
- Часть wellness-платформы и программ корпоративного здоровья
- Потенциал монетизации: премиум-отчёты, интеграция с психологом, аналитика по месяцам
- Социальная миссия - поддержка трезвости

### User Scenarios
1. Ежедневная отметка (пил/не пил)
2. Просмотр истории за последние 7-30 дней
3. Еженедельный отчёт (по понедельникам)
4. Чтение мотивационных статей
5. Мотивационные напоминания

## 2. Frontend Technical Stack

### 2.1 Frontend (Mobile Application)

#### Primary Choice: React Native
**Rationale**:
- Кроссплатформенная разработка (iOS + Android)
- Большое сообщество и экосистема
- REST API интеграция с FastAPI
- Поддержка push-уведомлений через FCM
- Оптимально для MVP

**Core Dependencies:**
- `react-native: 0.76.1` (актуальная версия с поддержкой React 18)
- `typescript: 5.3.3`
- `react-navigation: ^6.1.0`
- `react-native-gesture-handler: ^2.16.0`
- `react-native-reanimated: ^3.15.0`
- `react-native-screens: ^3.31.0`
- `react-native-safe-area-context: ^4.10.0`
- `@tanstack/react-query: ^5.0.0` (для управления API запросами и кэшированием)
- `zustand: ^4.5.0` (лёгкое state management)
- `axios: ^1.7.0` (для REST API)
- `@react-native-async-storage/async-storage: ^1.23.0` (для локального хранения данных)
- `react-native-mmkv-storage: ^2.12.0` (быстрое асинхронное хранилище)
- `react-native-push-notification: ^8.1.0` (для локальных уведомлений)
- `@react-native-firebase/app: ^18.0.0` (Firebase интеграция)
- `@react-native-firebase/messaging: ^18.0.0` (FCM push-уведомления)
- `expo-dev-client: ^4.0.0` (для разработки, опционально)
- `react-native-date-picker: ^4.3.0`
- `@react-native-community/netinfo: ^11.3.0` (проверка подключения к интернету)

#### API Integration с обработкой ошибок и retry

```typescript
// api/client.ts
import axios, { AxiosInstance, AxiosError, InternalAxiosError } from 'axios';
import AsyncStorage from '@react-native-async-storage/async-storage';
import { NetInfoState } from '@react-native-community/netinfo';

// Типы для API ответов
interface ApiResponse<T> {
  data: T;
  message?: string;
  success: boolean;
}

interface ApiError {
  detail: string;
  error_code?: string;
  errors?: any[];
}

class ApiClient {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: __DEV__ 
        ? 'http://localhost:8000/api/v1' 
        : 'https://api.alcolog.com/api/v1',
      timeout: 15000,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    this.setupInterceptors();
  }

  private setupInterceptors() {
    // Request interceptor - добавляем токен
    this.client.interceptors.request.use(
      async (config) => {
        const token = await AsyncStorage.getItem('access_token');
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => Promise.reject(error)
    );

    // Response interceptor - обработка ошибок и обновление токена
    this.client.interceptors.response.use(
      (response) => response,
      async (error) => {
        const originalRequest = error.config;

        // Если ошибка 401 и есть refresh токен, пытаемся обновить
        if (error.response?.status === 401 && !originalRequest._retry) {
          const refreshToken = await AsyncStorage.getItem('refresh_token');
          
          if (refreshToken) {
            try {
              // Обновляем токен
              const newTokens = await this.refreshTokens(refreshToken);
              
              // Сохраняем новые токены
              await AsyncStorage.setItem('access_token', newTokens.access_token);
              await AsyncStorage.setItem('refresh_token', newTokens.refresh_token);
              
              // Повторяем оригинальный запрос
              originalRequest._retry = true;
              originalRequest.headers.Authorization = `Bearer ${newTokens.access_token}`;
              
              return this.client(originalRequest);
            } catch (refreshError) {
              // Если не удалось обновить токен, очищаем хранилище
              await AsyncStorage.multiRemove(['access_token', 'refresh_token']);
              
              // Перенаправляем на экран логина
              // TODO: использовать navigation service
              return Promise.reject(refreshError);
            }
          }
        }

        return Promise.reject(error);
      }
    );
  }

  private async refreshTokens(refreshToken: string) {
    const response = await this.client.post('/auth/refresh', {
      refresh_token: refreshToken,
    });
    
    return response.data;
  }

  // Generic GET request с retry
  async get<T>(url: string, params?: any, config?: any): Promise<ApiResponse<T>> {
    try {
      const response = await this.client.get(url, { params, ...config });
      return response.data;
    } catch (error) {
      throw this.handleError(error);
    }
  }

  // Generic POST request
  async post<T>(url: string, data?: any, config?: any): Promise<ApiResponse<T>> {
    try {
      const response = await this.client.post(url, data, config);
      return response.data;
    } catch (error) {
      throw this.handleError(error);
    }
  }

  // Generic PUT request
  async put<T>(url: string, data?: any, config?: any): Promise<ApiResponse<T>> {
    try {
      const response = await this.client.put(url, data, config);
      return response.data;
    } catch (error) {
      throw this.handleError(error);
    }
  }

  // Generic DELETE request
  async delete<T>(url: string, config?: any): Promise<ApiResponse<T>> {
    try {
      const response = await this.client.delete(url, config);
      return response.data;
    } catch (error) {
      throw this.handleError(error);
    }
  }

  // Централизованная обработка ошибок
  private handleError(error: any) {
    if (axios.isAxiosError(error)) {
      const axiosError = error as AxiosError<ApiError>;
      
      if (axiosError.response) {
        // Сервер ответил ошибкой
        const apiError = axiosError.response.data as ApiError;
        return new Error(apiError.detail || 'API Error occurred');
      } else if (axiosError.request) {
        // Запрос не был отправлен (нет интернета)
        return new Error('No internet connection. Please check your network.');
      } else {
        // Другая ошибка
        return new Error('An unexpected error occurred');
      }
    }
    
    return error;
  }
}

// Экспорт экземпляра клиента
export const apiClient = new ApiClient();
```

#### Alternative: Flutter
**Rationale**:
- Высокая производительность
- Нативный рендеринг
- Единый код для всех платформ
- Хорошая документация
- REST API интеграция

**Core Dependencies**:
- `flutter: ^3.0.0`
- `provider: ^6.0.0`
- `go_router: ^6.0.0`
- `http: ^1.1.0` (для REST API)
- `firebase_core: ^2.0.0` (только для push-уведомлений)
- `firebase_messaging: ^14.0.0` (только для push-уведомлений)

#### State Management с Zustand (современный подход)

```typescript
// stores/userStore.ts
import { create } from 'zustand';
import { persist, createJSONStorage } from 'zustand/middleware';
import { apiClient } from '../api/client';
import AsyncStorage from '@react-native-async-storage/async-storage';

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
}

interface UserState {
  user: User | null;
  isLoading: boolean;
  error: string | null;
  isAuthenticated: boolean;
  
  // Actions
  login: (email?: string, password?: string, anonymousId?: string) => Promise<void>;
  logout: () => Promise<void>;
  updateUser: (data: Partial<User>) => Promise<void>;
  refreshUser: () => Promise<void>;
  clearError: () => void;
}

export const useUserStore = create<UserState>()(
  persist(
    (set) => ({
      user: null,
      isLoading: false,
      error: null,
      isAuthenticated: false,

      login: async (email?, password?, anonymousId?) => {
        set({ isLoading: true, error: null });
        
        try {
          const response = await apiClient.post<{ user: User; access_token: string; refresh_token: string }>(
            '/auth/login',
            { email, password, anonymous_id: anonymousId || '' }
          );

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

      logout: async () => {
        set({ isLoading: true });
        
        try {
          await AsyncStorage.multiRemove(['access_token', 'refresh_token']);
          
          set({
            user: null,
            isAuthenticated: false,
            isLoading: false,
          });
        } catch (error) {
          set({ isLoading: false });
          throw error;
        }
      },

      updateUser: async (data) => {
        set({ isLoading: true });
        
        try {
          const response = await apiClient.put<User>('/users/me', data);
          
          set((state) => ({
            user: state.user ? { ...state.user, ...response.user } : null,
            isLoading: false,
          }));
        } catch (error) {
          set({ isLoading: false, error: error.message });
          throw error;
        }
      },

      refreshUser: async () => {
        if (!set.state.isAuthenticated) return;
        
        try {
          const response = await apiClient.get<User>('/users/me');
          
          set((state) => ({
            user: state.user ? { ...state.user, ...response } : null,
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

// Селекторы для оптимизации рендеринга
export const selectUser = (state: UserState) => state.user;
export const selectIsAuthenticated = (state: UserState) => state.isAuthenticated;
```

### 2.2 Project Architecture & Structure

#### Рекомендуемая структура проекта

```
alcolog-mobile/
├── src/
│   ├── components/          # Переиспользуемые компоненты
│   │   ├── common/          # Общие UI компоненты
│   │   │   ├── Button.tsx
│   │   │   ├── Input.tsx
│   │   │   ├── Card.tsx
│   │   │   ├── Loading.tsx
│   │   │   └── Modal.tsx
│   │   ├── record/          # Компоненты для записей
│   │   │   ├── RecordCard.tsx
│   │   │   ├── RecordForm.tsx
│   │   │   └── CalendarStrip.tsx
│   │   └── chart/           # Компоненты графиков
│   │       ├── StreakChart.tsx
│   │       └── StatsChart.tsx
│   ├── screens/             # Экраны приложения
│   │   ├── Auth/
│   │   │   ├── LoginScreen.tsx
│   │   │   ├── RegisterScreen.tsx
│   │   │   └── WelcomeScreen.tsx
│   │   ├── Records/
│   │   │   ├── TodayScreen.tsx
│   │   │   ├── HistoryScreen.tsx
│   │   │   └── CalendarScreen.tsx
│   │   ├── Stats/
│   │   │   ├── DashboardScreen.tsx
│   │   │   ├── WeeklyReportScreen.tsx
│   │   │   └── StatsScreen.tsx
│   │   ├── Articles/
│   │   │   ├── ArticlesListScreen.tsx
│   │   │   └── ArticleDetailScreen.tsx
│   │   └── Settings/
│   │       ├── SettingsScreen.tsx
│   │       ├── ProfileScreen.tsx
│   │       └── NotificationsScreen.tsx
│   ├── navigation/          # Навигация
│   │   ├── RootNavigator.tsx
│   │   ├── AuthNavigator.tsx
│   │   └── TabNavigator.tsx
│   ├── services/            # API и бизнес-логика
│   │   ├── api/
│   │   │   ├── client.ts
│   │   │   ├── auth.ts
│   │   │   ├── records.ts
│   │   │   └── articles.ts
│   │   ├── storage/
│   │   │   ├── asyncStorage.ts
│   │   │   └── secureStorage.ts
│   │   └── notifications/
│   │       ├── push.ts
│   │       └── local.ts
│   ├── stores/              # Zustand stores
│   │   ├── userStore.ts
│   │   ├── recordStore.ts
│   │   └── articleStore.ts
│   ├── hooks/               # Custom React hooks
│   │   ├── useAuth.ts
│   │   ├── useRecords.ts
│   │   ├── useArticles.ts
│   │   └── useOfflineSync.ts
│   ├── utils/               # Утилиты и хелперы
│   │   ├── date.ts
│   │   ├── validation.ts
│   │   └── constants.ts
│   ├── types/               # TypeScript типы
│   │   ├── api.ts
│   │   ├── models.ts
│   │   └── navigation.ts
│   ├── theme/               # Тема оформления
│   │   ├── colors.ts
│   │   ├── typography.ts
│   │   └── spacing.ts
│   ├── assets/              # Статические ресурсы
│   │   ├── images/
│   │   ├── fonts/
│   │   └── icons/
│   └── config/              # Конфигурация
│       ├── app.ts
│       └── env.ts
├── android/                 # Android нативный код
├── ios/                     # iOS нативный код
├── __tests__/               # Тесты
├── e2e/                     # E2E тесты
├── App.tsx                  # Корневой компонент
└── package.json
```

### 2.3 Frontend Integrations

#### Calendar Integration (нативная интеграция)
- **React Native Calendars** (iOS/Android): Использование `react-native-calendars` для отображения календаря
- **Device Calendar Integration** (опционально): `react-native-add-calendar-event` для добавления событий в нативный календарь
- **Permission Handling**: Запрос разрешений через `react-native-permissions`
- **EventKit Framework** (iOS): Нативная интеграция с календарём iOS
- **Calendar Provider** (Android): Нативная интеграция с календарём Android

#### Health Integration (нативная интеграция)
- **Apple HealthKit**: `react-native-health` для записи данных о трезвости
- **Google Fit Connect**: `react-native-google-fit` для Android
- **Strava Integration** (опционально): Поддержка синхронизации с фитнес-трекерами
- **Data Types**: Запись sobriety streaks, dry days как health metrics

#### External APIs
- **Health APIs**: Интеграция с Apple HealthKit, Google Fit через REST API
- **Content APIs**: Получение статей из доверенных источников (REST API)
- **Analytics APIs**: Собственная аналитика на базе Python + PostgreSQL
- **Email Services**: Отправка отчетов через SendGrid или AWS SES
- **File Storage**: AWS S3 или Google Cloud Storage для статических файлов

### 2.3 Frontend Performance & Scalability

#### Performance Optimization
- Lazy loading для статей
- Кэширование изображений и контента
- Offline-first подход с использованием @react-native-async-storage/async-storage и Redux Persist
- Оптимизация запросов к API
- Использование React.memo и useMemo для оптимизации рендеринга

#### Error Handling & Performance Monitoring
- Error Boundary для обработки ошибок на уровне React
- Reactotron для отладки и мониторинга производительности в режиме разработки
- Sentry для отслеживания ошибок в продакшене
- Firebase Crashlytics для отслеживания крашей приложения

### 2.4 Frontend Development & Deployment

#### Development Environment
- **IDE**: VS Code, Android Studio, Xcode
- **Package Manager**: npm, yarn
- **Type Safety**: TypeScript ^5.3.0
- **State Management**: Redux Toolkit, Zustand или Context API
- **Navigation**: React Navigation
- **Testing**: Jest, React Native Testing Library
- **Linting**: ESLint, Prettier
- **CI/CD**: GitHub Actions, Bitrise, Codemagic

#### Frontend Deployment
- **Android**: Google Play Store
- **iOS**: Apple App Store
- **Web**: PWA версия (опционально)
- **API Gateway**: Nginx + SSL termination

#### Infrastructure
- **Cloud Provider**: AWS, Google Cloud, Azure
- **CDN**: CloudFront (AWS), Cloud CDN (GCP) для доставки статических ресурсов

### 2.5 Frontend Monitoring & Analytics

#### Application Monitoring
- **Error Tracking**: Sentry, Bugsnag
- **Performance Monitoring**: Flipper, Reactotron
- **API Requests**: React Query / TanStack Query для управления состоянием запросов
- **User Analytics**: Google Analytics, Mixpanel
- **Crash Reporting**: Firebase Crashlytics

## 3. Frontend Implementation Roadmap

### Phase 1: MVP (1-2 месяца)
- [ ] Настройка проекта React Native
- [ ] Firebase интеграция
- [ ] Анонимная аутентификация
- [ ] Ежедневная отметка (пил/не пил)
- [ ] Локальное хранение данных
- [ ] Базовый UI (1 экран)
- [ ] Push-уведомления

### Phase 2: Core Features (2-3 месяца)
- [ ] История за 7-30 дней
- [ ] Еженедельные отчёты
- [ ] Интеграция статей
- [ ] Календарный вид
- [ ] Настройки уведомлений
- [ ] Адаптивный дизайн

### Phase 3: Advanced Features (3-4 месяца)
- [ ] Premium подписка
- [ ] Расширенная аналитика
- [ ] Интеграция с календарем
- [ ] Экспорт данных
- [ ] Персональные рекомендации
- [ ] A/B тестирование

### Phase 4: Scale & Optimize (2-3 месяца)
- [ ] Performance optimization
- [ ] Advanced analytics
- [ ] API third-party сервисов
- [ ] HealthKit integration
- [ ] Multi-language support

## 4. Frontend Risk Assessment

### Technical Risks
- **Performance Issues**: Оптимизация рендеринга, memory leaks
- **Platform Compatibility**: Различия между iOS и Android
- **Dependency Updates**: Управление обновлениями библиотек
- **App Store Guidelines**: Соответствие требованиям магазинов приложений

### Operational Risks
- **App Store Review**: Время на одобрение обновлений
- **Version Management**: Управление различиями между версиями приложения
- **Offline Support**: Обеспечение работы приложения без интернета

### Business Risks
- **User Experience**: Качество интерфейса и юзабилити
- **App Store Competition**: Конкуренция в магазинах приложений
- **User Acquisition**: Привлечение пользователей в мобильном сегменте

### Mitigation Strategies
- **Code Quality**: Автоматические тесты, code review, linting
- **Performance Testing**: Тестирование на различных устройствах
- **Continuous Integration**: Автоматические сборки и тестирование
- **User Feedback**: Регулярный сбор отзывов и улучшений

## 6. Security & Privacy (Frontend)

### Device-Level Security
- **Biometric Authentication**: Face ID / Touch ID для входа в приложение
- **Device Binding**: Привязка токенов к конкретному устройству
- **Keychain/Keystore**: Безопасное хранение токенов в системном хранилище
- **Root/Jailbreak Detection**: Блокировка приложения на рутованных устройствах
- **SSL Pinning**: SSL сертификат pinning для API запросов

### Data Protection
- **Local Data Encryption**: Шифрование локального хранилища (AsyncStorage с шифрованием)
- **Secure HTTP Communication**: Certificate pinning и HSTS
- **Sensitive Data Logs**: Исключение логирования чувствительных данных
- **Screenshot Prevention** (опционально): Блокировка скриншотов на экранах с личной информацией

### Privacy Compliance
- **GDPR Compliance**: Право на удаление данных
- **Privacy Policy**: Отображение privacy policy при первом запуске
- **Data Export**: Функционал экспорта пользовательских данных
- **Cookie Consent**: Управление аналитикой

## 7. Updated Implementation Roadmap (Modern Approach)

### Phase 1: MVP Foundation (4-6 недель)
- [ ] **Setup**: Инициализация React Native проекта с Expo
- [ ] **Architecture**: Настройка навигации, store (Zustand), API клиента
- [ ] **Authentication**: Анонимный вход, регистрация (с валидацией)
- [ ] **Core Screen**: Ежедневная отметка (пил/не пил) с анимацией
- [ ] **Local Storage**: Сохранение записей локально с MMKV
- [ ] **Push Notifications**: Firebase FCM настройка
- [ ] **Error Boundaries**: Глобальная обработка ошибок

### Phase 2: Core Features (6-8 недель)
- [ ] **History Screen**: Календарьный вид записей (неделя/месяц)
- [ ] **Stats Dashboard**: Графики трезвости, серии, статистика
- [ ] **Weekly Reports**: Автоматическая генерация по понедельникам
- [ ] **Articles Screen**: Список статей с категориями
- [ ] **Article Detail**: Чтение статьи с progress tracking
- [ ] **Settings**: Настройки уведомлений, timezone, язык
- [ ] **Offline Mode**: Полноценная работа без интернета

### Phase 3: Advanced Features (8-10 недель)
- [ ] **Calendar Integration**: Добавление событий в нативный календарь
- [ ] **Health Integration**: Запись streaks в HealthKit / Google Fit
- [ ] **Premium Paywall**: Paywall экран, подписка через RevenueCat
- [ ] **Advanced Analytics**: Месячная статистика, тренды
- [ ] **Export Data**: Экспорт в CSV/PDF
- [ ] **Dark Mode**: Темная тема
- [ ] **Localization**: Поддержка русского и английского

### Phase 4: Polish & Production (4-6 недель)
- [ ] **Performance Optimization**: Profile тесты, оптимизация рендеринга
- [ ] **Animations**: Плавные анимации переходов
- [ ] **Onboarding**: Туториал для новых пользователей
- [ ] **App Store Assets**: Иконки, скриншоты, описания
- [ ] **Testing**: E2E тесты, Beta testing
- [ ] **Release**: Деплой в TestFlight и Google Play Beta

## 8. Cost Estimation (Updated)

### Development Costs
- **Frontend Development**: 2-3 месяца (Senior React Native Developer)
- **UI/UX Design**: 4-6 недель (UI/UX Designer)
- **Testing**: 4-6 недель (QA Engineer)
- **App Store Submission**: 2-4 недели (review process)

### Infrastructure Costs (Monthly)
- **Firebase**: Free (Spark plan) - $0
- **CI/CD**: GitHub Actions - $0
- **CDN**: CloudFront - ~$10-20/month
- **Analytics**: Mixpanel - Free tier
- **Crashlytics**: Free tier
- **Total Infrastructure**: ~$10-20/month

### Monetization Strategy
- **Free Tier**: Ежедневная отметка, 7-дневная история, базовые отчёты
- **Premium Tier**: $2.99/месяц или $19.99/год
  - История за 30/90/365 дней
  - Расширенная аналитика и графики
  - Экспорт данных
  - Персональные рекомендации
  - Приоритетная поддержка
  - Темы оформления

## 9. Success Metrics (Updated)

### User Engagement Targets
- **DAU/MAU Ratio**: > 20% (дневные активные / месячные активные)
- **7-Day Retention**: > 40%
- **30-Day Retention**: > 20%
- **Daily Mark Completion**: > 70%
- **Average Session Duration**: > 2 минут
- **App Store Rating**: > 4.5 stars

### Technical Performance Targets
- **App Launch Time**: < 2 секунды
- **Screen Transition**: < 300ms
- **Crash-Free Users**: > 99.5%
- **API Latency (P50)**: < 500ms
- **API Latency (P95)**: < 1500ms
- **Memory Usage**: < 150MB
- **APK Size**: < 50MB

### Business Metrics
- **Conversion Free → Premium**: > 5%
- **Monthly Recurring Revenue (MRR)**: растёт каждый месяц
- **Customer Acquisition Cost (CAC)**: < $5
- **Lifetime Value (LTV)**: > $30

---

*End of Frontend Requirements*
</environment_details>
</environment_details>