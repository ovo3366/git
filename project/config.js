module.exports = {
	db: "mysql",
	web: {
		port: 5000,
		host: "0.0.0.0"
	},
	mysql: {
		port: 3308,
		host: "127.0.0.1",
		user: "root",
		password: "root",
		database: "project_db",
		log: false,
		timezone:"08:00"
	}
}
