var Controller = require("../core/controller.js");
const nodemailer = require("nodemailer");
const md5 = require("md5");

/**
 * 验证码token
 */
class Code_token extends Controller {
	/**
	 * 构造函数
	 * @param {Object} config 配置参数
	 */
	constructor(config) {
		// 传参给父类构造函数
		super(
			Object.assign({
					// 选择的模板那路径模板
					tpl: "./code_token/",
					// 选择的服务
					service: "code_token",
					// get API路由
					get_api: ["send_email","verify_email_code"]
				},
				config
			)
		);
	}
}

/**
 * 发送验证码到邮箱API
 * @param {Object} ctx http请求上下文
 */
Code_token.prototype.send_email = async function(ctx) {
	let query = ctx.request.query;
	if (query.email){
		let code = Math.floor(Math.random() * 900000) + 100000; //随机生成 6位数的验证码
		// 建立一个smtp连接
		let transporter = nodemailer.createTransport({
			host: 'smtp.qq.com', // 端口 这里是QQ邮箱 网易邮箱为 smtp.163.com
			// secure: true, // 是否使用TLS，true，端口为465，否则其他或者568
			secureConnection: true, //安全的发邮件 使用了 SSL
			port: 465, // SMTP端口
			auth: {
				user: '3216252476@qq.com', //你自己的邮箱
				pass: 'puuqglgygxwmdghb' // 不是qq密码，是POP3/SMTP服务授权码(下面有链接教程)
			},
			rejectUnauthorized: false
		});
		// 配置相关参数
		let options = {
			from: '3216252476@qq.com', //发件人地址(可直接填发件人的邮箱)
			to: query.email, //接收者名单(多个以逗号分隔)
			subject: '找回密码', // 邮件内容标题
			//text: `验证码为：${code}`,// 发送text文本格式的内容
			html: `<h1>验证码为：${code}</h1>` //html格式的内容
		};
		transporter.sendMail(options, async (err, msg) => {
			if (err) {
				console.log(err)
			}else {
				console.log('发送成功')
				transporter.close //关闭连接
			}
		});
		let now = new Date();
		let date = Date.parse(now);
		now.setMinutes(now.getMinutes()+10);
		now.setHours(now.getHours()+8);
		let token = md5(code + "_" + date);
		let body = {
			token,
			code,
			"expire_time":now
		}
		let result = await this.service.add(body, this.config);
		if (this.service.error) {
			return {
				error: this.service.error,
			};
		}
		return {
			result,
			token
		};
	}else {
		return {
			error: {
				code: 30000,
				message: "参数错误"
			}
		};
	}
};

/**
 * 验证验证码是否正确
 * @param {Object} ctx http请求上下文
 */
Code_token.prototype.verify_email_code = async function(ctx) {
	let query = ctx.request.query;
	if (query.token && query.code){
		let obj = await this.service.get_obj({
			"token": query.token
		},{like:false});
		if (obj) {
			let now = new Date();
			if (new Date(obj.expire_time).getTime()>now.getTime()){
				if (obj.code === query.code){
					return {
						result: 1
					}
				}else {
					return {
						error: {
							code: 30000,
							message: "验证码错误"
						}
					};
				}
			}else {
				return {
					error: {
						code: 30000,
						message: "验证码已失效"
					}
				};
			}
		}else {
			return {
				error: {
					code: 30000,
					message: "token请求错误"
				}
			};
		}
	}else {
		return {
			error: {
				code: 30000,
				message: "参数错误"
			}
		};
	}

};

module.exports = Code_token;
